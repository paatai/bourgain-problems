# bb-singular -- ALT.md (alternate constructor, first pass, independent)

Role: ALTERNATE CONSTRUCTOR. Written 2026-12-05 12:51 PT.
Read before writing: PROTOCOL.md, prompts/ROLES.md, NOTE.md Sections 1, 2, 3 and 5 only.
NOT read: NOTE.md Sec. 4 (and Sec. 6), STATUS.md, NOTE.draft*, any CONSTRUCTOR*/KILLER*/NUMERICS* file,
code/killer, code/numerics, the coordinator's certification scripts.
Code: code/alt/alt_perturb_certify.py -> code/alt/alt_perturb_certify.out (exact arithmetic, about 5 s,
last line "ALL CERTIFICATES VALID"); code/alt/alt_stress_random.py -> code/alt/alt_stress_random.out
(random stress test, exact construction and (S), NUMERICAL (N)).

Tags: PROVED = complete proof written here (the author's proof; still pending the hostile audit and blind
reconstruction required by PROTOCOL.md). NUMERICAL = floating-point evidence only. FAILED = route that does not work.

---------------------------------------------------------------------------------------------------------
## 0. Summary

**T1: r(n) = max(n#n, n+1) for every n >= 2 -- PROVED.**

How it works. There is no Bertini argument, dimension count, genericity argument or classification of
spaces of singular matrices, and no value of n#n is used:

1. *Smooth-point criterion* (Lemma 5). Let V have (N) and let M in V have rank n-1, with M xi = 0 and
   eta^T M = 0. Since adj(M) = c xi eta^T with c != 0, the differential of det|_V at M is
   X -> c eta^T X xi. By (N) this is a nonzero functional, so M is a smooth point of the real hypersurface
   {det = 0} in V, with tangent hyperplane T_M = {X in V : eta^T X xi = 0}.
   **If T_M contains one invertible matrix, then V is spanned by its singular elements.**
   Proof idea: an intermediate-value argument plus Euler's identity. The zero set contains curves through M
   tangent to every direction of T_M, so its span contains T_M. It also contains a point off T_M, because
   otherwise det would vanish near M on T_M, hence on all of T_M.
2. *Two explicit one-basis-vector perturbations* (Lemmas 7 and 8). These create the configuration of step 1
   inside any (N)-space V of dimension k >= n+1. They keep (N), which is an open condition, and they keep the
   dimension.
   - Rank raising: V has a nonzero singular element M_0 because k > n. If rank M_0 < n-1, replace M_0 in a
     basis by M_0 + tau N, which has rank n-1.
   - Repair: suppose T_M has no invertible element. Take a rank-(n-1) element Z of T_M with ker Z != ker M;
     such a Z exists by (N). Replace Z in a basis (M, Z, A, ...) by Z - eps E, where eta^T A xi = 1,
     eta^T E xi = 1 and eta_Z^T E xi_Z = eta_Z^T A xi_Z - 1. Then the new space contains
     Y = Z + eps(A - E). This Y satisfies eta^T Y xi = 0 exactly, and det Y = c_Z eps + O(eps^2) != 0.

Consequences. Every k-dimensional (N)-space with k >= n+1 is a limit of k-dimensional (N)-spaces that are
spanned by singular matrices (Proposition 9; density). Taking k = max(n#n, n+1) gives r(n) <= max(n#n, n+1).
The lower bounds are elementary (Lemma 2).

Also PROVED here:
- Easy facts: r(n) >= n#n; r(n) >= n+1, because an n-dimensional (N)-space has no nonzero singular element;
  and r(n) <= n#n + 1 by adding one **rank-one** matrix (Lemma 3, with a remark on why an invertible matrix
  is not enough).
- Criterion O1 (any n): V is not spanned iff V = R A_0 + H with A_0 + H inside GL_n iff A_0^{-1} H has no
  nonzero real eigenvalue (Sec. 6.1).
- Odd n: V is not spanned iff S(V) is a hyperplane of V. In that case det|_V = lambda^j g with
  ker lambda = S(V), j odd, lambda not dividing g, and g > 0 off ker lambda (Sec. 6.2).
- Bilinear form of OP4 (Sec. 6.3): span S(V) is the annihilator of the intersection over xi != 0 of
  beta_V(xi, R^n). So V is spanned iff the n-planes B(xi, R^n) of the attached bilinear map have no common
  nonzero vector. For dim V = n+1, V is spanned iff the n+1 maximal minors of [M_1 xi ... M_{n+1} xi] are
  linearly independent polynomials (Sec. 6.4).
- Structure of non-spanned (N)-spaces (Sec. 6.5).
- Explicit closed-form spaces (Sec. 6.6):
  - r(n) = n+1 for n = 2, 4, 8, via {L_x} + R E_11 with an explicit singular basis;
  - r(3) = 4, r(5) = 8, r(7) = 8, via a one-parameter octonionic family V_n(eps), 0 < |eps| < 2, with a hand
    proof (for n = 3 there is an integer system of four singular 3x3 matrices);
  - r(6) = 8, via V_6(1/2), with a small explicit certificate checked exactly.
- Observation (Sec. 6.6(e)): the octonion product restricted to a 6-dimensional imaginary subspace gives an
  8-dimensional (N)-space in M_6(R) with **no element of rank 5**. So the rank-raising step cannot be
  dropped in general.

---------------------------------------------------------------------------------------------------------
## 1. Notation and standing facts

M_n = M_n(R), n >= 2. <X,Y> = tr(X^T Y), so eta^T X xi = <eta xi^T, X>. Sing = {X : det X = 0},
GL = GL_n(R). For a linear subspace V of M_n: S(V) = V ∩ Sing; (S) means span S(V) = V; (N) means: for all
nonzero xi, eta in R^n there is X in V with eta^T X xi != 0. ev_xi : V -> R^n, X -> X xi;
K_xi(V) = ker ev_xi. adj = adjugate, so X adj(X) = adj(X) X = det(X) I.

- (F1) (N) <=> ev_xi is onto R^n for every xi != 0. [ev_xi(V) is a proper subspace iff it lies in eta^perp for
  some eta != 0 iff eta^T X xi = 0 for all X in V.] Symmetrically, (N) <=> X -> X^T eta is onto for every
  eta != 0.
- (F2) (N) passes to superspaces.
- (F3) S(V) = union over xi != 0 of K_xi(V).
- (F4) (Jacobi) det(X + tY) is a polynomial in t with constant term det X and linear coefficient
  tr(adj(X) Y).
- (F5) If rank X = n-1, X xi = 0 and eta^T X = 0 (xi, eta != 0), then adj(X) = c xi eta^T with c != 0, hence
  tr(adj(X) Y) = c eta^T Y xi. [Some (n-1)-minor is nonzero, so adj X != 0. X adj X = 0 puts every column of
  adj X in ker X = R xi, and adj X . X = 0 puts every row in R eta^T.]
- (F6) (matrix determinant lemma) det(X + u v^T) = det X + v^T adj(X) u for all X. This is a polynomial
  identity; for invertible X it reads det X (1 + v^T X^{-1} u).
- (F7) A nonempty open subset of a finite-dimensional real vector space spans it. A polynomial vanishing on a
  nonempty open subset of such a space is identically zero; hence a proper real-algebraic subset has empty
  interior.

---------------------------------------------------------------------------------------------------------
## 2. Easy facts

**Lemma 1 (dictionary). PROVED.**
(a) r(n) := min{dim V : V has (N) and (S)} equals the least r for which there are singular
L^(1),...,L^(r) satisfying (5.29).
(b) n#n = min{dim V : V has (N)}.

Proof. (a) Given such a system, V = span L^(s) has (S), has (N) by (5.29), and has dim V <= r. Conversely,
if V has (N) and (S) with dim V = d, then S(V) spans V and therefore contains a basis L^(1),...,L^(d) of
singular matrices. If eta^T L^(s) xi = 0 for all s, then eta^T X xi = 0 on V, so (N) gives (5.29).
(b) If V has (N) with basis M_1..M_k, then (xi, eta) -> (eta^T M_s xi)_s is a nonsingular bilinear map
R^n x R^n -> R^k. Conversely, each component of a nonsingular bilinear map B : R^n x R^n -> R^k has the form
eta^T M_s xi, and span(M_s) has (N) and dimension <= k. ∎

**Lemma 2 (lower bounds). PROVED.** If V has (N), then dim V >= n. If moreover dim V = n, then
S(V) = {0}. Hence n#n >= n, r(n) >= n#n and r(n) >= n+1.

Proof. By (F1) ev_xi : V -> R^n is onto, so dim V >= n. If dim V = n, then ev_xi is bijective for every
xi != 0, so X xi = 0 with xi != 0 forces X = 0. Thus every nonzero element of V is invertible and
span S(V) = {0} != V. ∎

**Lemma 3 (one extra rank-one matrix; r(n) <= n#n + 1). PROVED.** If V_0 has (N), there is V containing V_0
with dim V <= dim V_0 + 1 that has (N) and (S).

Proof. If V_0 is contained in Sing, take V = V_0. Otherwise pick A in V_0 ∩ GL. Then
adj(A) = det(A) A^{-1} != 0, so there are u, v with v^T adj(A) u != 0. Put C = u v^T, which is singular
because it has rank one and n >= 2, and put V = V_0 + R C. By (F6),
det(X + tC) = det X + t p(X) for X in V_0, where p(X) := v^T adj(X) u is a polynomial with p(A) != 0. On the
nonempty open set U = {X in V_0 : p(X) != 0}, the matrix X - (det X / p(X)) C lies in S(V); so does C. Hence
U lies in span S(V), so V_0 = span U lies in span S(V) by (F7), and V = span S(V). (N) holds by (F2). ∎

*Remark (why rank one).* For invertible C, t -> det(X + tC) has degree n. For odd n it has a real root
t(X), which gives V_0 ⊂ span S(V) + R C. But nothing then puts C into span S(V): the points X + t(X) C may
all lie in one hyperplane of V. The rank-one choice makes det(X + tC) affine in t and puts C itself into
S(V).

---------------------------------------------------------------------------------------------------------
## 3. The smooth-point criterion

**Lemma 4. PROVED.** Let W be a finite-dimensional real vector space and f : W -> R a homogeneous polynomial
of degree d >= 1. Let x_0 in W satisfy f(x_0) = 0 and df(x_0) != 0, and put T := ker df(x_0). If f does not
vanish identically on T, then the zero set Z(f) spans W.

Proof. Let L := span Z(f), a closed linear subspace. Fix v with df(x_0) v = 1. By Euler's identity,
df(x_0) x_0 = d f(x_0) = 0, so x_0 lies in T.

*Step 1 (curves in Z(f)).* Fix y in T and put g(t,s) := f(x_0 + t y + s v). This is a polynomial with
g(0,0) = 0, d_s g(0,0) = 1 and d_t g(0,0) = df(x_0) y = 0. By Taylor's theorem there is C >= 1 with
|g(t,s) - s| <= C (t^2 + s^2) for |t|, |s| <= 1. For 0 < |t| <= 1/(4C) put sigma = 2 C t^2 (which is <= 1).
Then g(t, sigma) >= C t^2 (1 - 4C^2 t^2) > 0 and g(t, -sigma) <= -C t^2 (1 - 4C^2 t^2) < 0. By the
intermediate value theorem there is s(t) with |s(t)| < 2 C t^2 and z(t) := x_0 + t y + s(t) v in Z(f).

*Step 2 (T is contained in L).* For y in T we have (z(t) - x_0)/t = y + (s(t)/t) v -> y as t -> 0, and both
z(t) and x_0 lie in L. Hence y lies in L.

*Step 3 (a zero off T).* Now choose y in T with f(y) != 0. Suppose z(t) lies in T for every
0 < |t| <= 1/(4C). Since x_0 and y lie in T, so does s(t) v, which forces s(t) = 0 because v is not in T.
Then f(x_0 + t y) = 0 for all such t, so the polynomial p(t) = f(x_0 + t y) is identically zero. But by
homogeneity its t^d-coefficient is f(y) != 0, a contradiction. So some z(t) lies in Z(f) \ T.

T is a hyperplane, T is contained in L, and L is not contained in T; therefore L = W. ∎

**Lemma 5 (criterion for (S)). PROVED.** Let V have (N), and let M in V have rank n-1 with M xi = 0 and
eta^T M = 0. Put T_M := {X in V : eta^T X xi = 0}. If T_M contains an invertible matrix, then V has (S).

Proof. f := det|_V is homogeneous of degree n and f(M) = 0. By (F4) and (F5),
df(M)(X) = tr(adj(M) X) = c eta^T X xi with c != 0. This functional is nonzero on V by (N), and its kernel
is T_M. An invertible Y in T_M has f(Y) != 0. Lemma 4 with W = V gives span Z(f) = span S(V) = V. ∎

---------------------------------------------------------------------------------------------------------
## 4. The perturbation lemmas

**Lemma 6 (openness of (N)). PROVED.** For Y = (Y_1,...,Y_k) in (M_n)^k put
m(Y) := min over |xi| = |eta| = 1 of max_s |eta^T Y_s xi|. Then:
- span(Y) has (N) iff m(Y) > 0;
- |m(Y) - m(Y')| <= max_s ||Y_s - Y'_s||_op.

Hence if span(Y) has (N) and Y(t) -> Y, then span(Y(t)) has (N) for all small t. If moreover the Y_s are
independent, so are the Y_s(t) for small t.

Proof. The minimum over the compact set S^{n-1} x S^{n-1} is attained, so m(Y) > 0 iff (N) holds (by
homogeneity). For fixed unit xi, eta,
| max_s |eta^T Y_s xi| - max_s |eta^T Y'_s xi| | <= max_s |eta^T (Y_s - Y'_s) xi| <= max_s ||Y_s - Y'_s||_op;
now take the minimum over (xi, eta). Independence is the nonvanishing of some k x k minor of the
coordinate matrix, an open condition. ∎

**Lemma 7 (rank raising). PROVED.** Let V have (N) and dim V = k >= n+1. Then there are a basis
(M_0, B_2, ..., B_k) of V and N in M_n such that, for every sufficiently small tau != 0, the space
V_1(tau) := span(M_0 + tau N, B_2, ..., B_k) has (N), has dimension k, and contains the rank-(n-1) matrix
M_0 + tau N. (If rank M_0 = n-1 already, N = 0 and V_1 = V.)

Proof. Fix xi != 0. By (F1), dim K_xi(V) = k - n >= 1, so there is M_0 != 0 in V with M_0 xi = 0; let
r := rank M_0, which lies in [1, n-1]. If r < n-1, write M_0 = P D_r Q with P, Q in GL and
D_j := diag(1,...,1,0,...,0) (j ones), and put N := P (D_{n-1} - D_r) Q. Then
M_0 + tau N = P diag(1^r, tau^{n-1-r}, 0) Q has rank n-1 for tau != 0. Complete M_0 to a basis
(M_0, B_2, ..., B_k). As tau -> 0 the new basis tends to the old one, so Lemma 6 gives (N) and dimension k
for small tau. ∎

**Lemma 8 (repair of the tangent hyperplane). PROVED.** Let V_1 have (N) and dim V_1 = k >= 3, and let
M in V_1 have rank n-1 with M xi = 0 and eta^T M = 0. Then either V_1 has (S), or there are a basis
(M, Z, A, B_4, ..., B_k) of V_1 and E in M_n such that, for every sufficiently small eps != 0, the space
V_2(eps) := span(M, Z - eps E, A, B_4, ..., B_k) has (N), dimension k, and (S).

Proof. alpha(X) := eta^T X xi is a nonzero functional on V_1 by (N). T := ker alpha = T_M is a hyperplane of
V_1, and M lies in T.

*Case 1: T contains an invertible matrix.* Then V_1 has (S) by Lemma 5.

*Case 2: T is contained in Sing.*

(i) Choice of Z. Let T° := {Z in T : rank Z = n-1}. Since T is contained in Sing, T° is T minus the common
zero set in T of all (n-1)-minors. That zero set is a proper algebraic subset of T (M is not in it), so T° is
dense in T by (F7). Suppose every Z in T° had ker Z = R xi. Then Z xi = 0 on T°, hence on T by continuity.
Pick A_1 in V_1 \ T and eta' != 0 with eta'^T A_1 xi = 0 (possible since n >= 2). Then eta'^T X xi = 0 for
all X in V_1 = T + R A_1, contradicting (N). Hence some Z in T° has ker Z = R xi_Z with xi_Z not in R xi.
Let ker Z^T = R eta_Z. Then Z is not a multiple of M, and the rank-one matrices eta xi^T and eta_Z xi_Z^T are
linearly independent.

(ii) Choice of A and E. Choose A in V_1 with alpha(A) = 1. The functionals X -> <eta xi^T, X> and
X -> <eta_Z xi_Z^T, X> are linearly independent on M_n, so there is E in M_n with

    eta^T E xi = 1,     eta_Z^T E xi_Z = eta_Z^T A xi_Z - 1.        (*)

(E need not lie in V_1.)

(iii) M and Z lie in T and are independent, and A is not in T. So M, Z, A are independent; complete them to
a basis (M, Z, A, B_4, ..., B_k) of V_1. As eps -> 0 the basis of V_2(eps) tends to this basis, so by
Lemma 6, V_2(eps) has (N) and dimension k for small eps.

(iv) M lies in V_2(eps), and so does Y_eps := (Z - eps E) + eps A = Z + eps (A - E). We have

    eta^T Y_eps xi = eta^T Z xi + eps (alpha(A) - eta^T E xi) = 0 + eps (1 - 1) = 0,

so Y_eps lies in T_M(V_2(eps)). By (F4), (F5) applied to Z (adj Z = c_Z xi_Z eta_Z^T, c_Z != 0), and (*):

    det Y_eps = det Z + eps tr(adj(Z)(A - E)) + O(eps^2) = eps c_Z eta_Z^T (A - E) xi_Z + O(eps^2)
              = c_Z eps + O(eps^2),

so Y_eps is invertible for small eps != 0.

(v) So V_2(eps) has (N) and contains M (rank n-1, kernel xi, cokernel eta), and T_M(V_2(eps)) contains the
invertible matrix Y_eps. By Lemma 5, V_2(eps) has (S). ∎

**Proposition 9 (main lemma). PROVED.** Let n >= 2, k >= n+1, and let V be an (N)-space with dim V = k.
Then there are k-dimensional (N)-spaces with (S) arbitrarily close to V, in the sense of bases (equivalently
in Gr(k, M_n)).

Proof. Apply Lemma 7, then Lemma 8 to V_1(tau). Both perturbations are arbitrarily small. ∎

**Corollary 9' (density). PROVED.** For k >= n+1, the k-dimensional (N)-spaces with (S) are dense in the
open set of k-dimensional (N)-spaces, so the non-spanned (N)-spaces have empty interior. The bound
k >= n+1 is sharp: n-dimensional (N)-spaces form an open set (nonempty exactly for n in {1, 2, 4, 8}, by the
theorem cited in Corollary 11), and they are never spanned (Lemma 2).

---------------------------------------------------------------------------------------------------------
## 5. Proof of T1

**Theorem 10 (= T1). PROVED.** For every n >= 2, r(n) = max(n#n, n+1).

Proof. The lower bound is Lemma 2. For the upper bound put k := max(n#n, n+1). By Lemma 1(b) there is an
(N)-space of dimension n#n. Add k - n#n matrices outside it; this number is 0 or 1 because n#n >= n. The
result is an (N)-space of dimension k by (F2), using k <= n+1 <= n^2. Proposition 9 gives a k-dimensional
(N)-space with (S), so r(n) <= k by Lemma 1(a). ∎

**Corollary 11.**
- (PROVED, given the cited classical theorem) n#n = n iff R^n carries a (not necessarily associative)
  division algebra structure, which happens iff n is in {1, 2, 4, 8} (Bott-Milnor 1958; Kervaire 1958;
  citation details to be checked by the literature role). Hence r(n) = n+1 for n in {2, 4, 8}, and
  r(n) = n#n for every other n >= 2.
- (PROVED) Values r(2..8) = 3, 4, 5, 8, 8, 8, 9. Here n#n = 2, 4, 4, 8, 8, 8, 8 for n = 2..8: the upper
  bounds come from complex, quaternion and octonion multiplication restricted to R^n x R^n, and the lower
  bounds 3#3 >= 4 and 5#5, 6#6, 7#7 >= 8 come from the Hopf-Stiefel condition. That condition requires
  binom(k,i) to be even for k - n < i < n. Check: k = 3, n = 3 fails at binom(3,1) = 3. k = 7 fails for
  n = 5, 6, 7 via binom(7,3) = 35, binom(7,2) = 21 and binom(7,1) = 7 respectively; smaller k fail likewise.
  Every further literature value of n#n transfers to r(n). For example, Hopf-Stiefel gives
  r(9) = 9#9 >= 16; the equality 9#9 = 16 is a literature value (attributed to K. Y. Lam) that I have not
  verified.

---------------------------------------------------------------------------------------------------------
## 6. Side results

### 6.1 Criterion O1 (any n). PROVED.
For a subspace V != 0 the following are equivalent:
- (i) V is not spanned by its singular elements;
- (ii) there are a hyperplane H of V and A_0 in V \ H with A_0 + H contained in GL;
- (iii) there are a hyperplane H of V and an invertible A_0 in V \ H such that no element of A_0^{-1} H has a
  nonzero real eigenvalue.

In this case S(V) is contained in H.

Proof. (i)=>(ii): span S(V) != V lies in some hyperplane H. For A_0 not in H, no element of A_0 + H lies in
H, so none is singular. (ii)=>(i): V = R A_0 + H and every element of V \ H equals c(A_0 + h) with c != 0, so
it is invertible; hence S(V) is contained in H. (ii)<=>(iii): A_0 is invertible, and
A_0 + h = A_0 (I + A_0^{-1} h) is invertible iff -1 is not an eigenvalue of A_0^{-1} h. Replacing h by t h
(t real, t != 0) shows this holds for all h in H iff no A_0^{-1} h has a nonzero real eigenvalue. ∎

### 6.2 Odd n: sign argument. PROVED.
Let n be odd and let V (any subspace) not be spanned. Then:
- S(V) is a hyperplane H of V;
- det|_V = lambda^j g with ker lambda = H, j odd, lambda not dividing g, and (after replacing lambda by
  -lambda) g > 0 on V \ H.

Conversely, if S(V) is a hyperplane, then V is not spanned. So for odd n: V is not spanned iff V ∩ GL is the
complement of a hyperplane consisting of singular matrices.

Proof. Take H containing S(V) and lambda with ker lambda = H, and let f = det|_V. f is not identically zero,
since otherwise S(V) = V. The open half-spaces U_+ = {lambda > 0} and U_- = {lambda < 0} are connected and f
does not vanish on them, so f has a constant sign on each. Since f(-x) = (-1)^n f(x) = -f(x) and -U_+ = U_-,
the two signs are opposite. For p in H and A with lambda(A) = 1, the polynomial t -> f(p + tA) has opposite
signs for t > 0 and t < 0, so f(p) = 0. Thus H is contained in S(V), and S(V) = H.

f vanishes on the real hyperplane H, so lambda divides f. Write f = lambda^j g with lambda not dividing g.
Then g != 0 on V \ H. If j were even, g would have opposite signs on U_+ and U_-, and the same argument would
force g = 0 on H, i.e. lambda | g, a contradiction. So j is odd and deg g = n - j is even, hence g has one
sign on U_+ and U_-; flipping lambda (allowed because j is odd) makes it positive. ∎

(Examples: R I + Skew_3 has det = a(a^2 + |s|^2), so j = 1. R I + {strictly upper triangular} has
det = a^n, so j = n.) For (N)-spaces, Corollary 9' shows that this situation has empty interior once
dim V >= n+1. Note that one never needs to destroy *all* linear factors of det|_V: Lemma 5 needs only one
smooth zero M whose tangent form eta^T(.)xi does not divide det|_V.

### 6.3 Bilinear criterion for (S) (an answer to OP4 in linear-algebra form). PROVED.
For a subspace V of M_n, let beta_V : R^n x R^n -> V^* be beta_V(xi, w)(X) := w^T X xi, and put
P_xi := beta_V(xi, R^n) and Q_eta := beta_V(R^n, eta). Then

    span S(V) = ann_V( ∩_{xi != 0} P_xi ) = ann_V( ∩_{eta != 0} Q_eta ).

Consequently the two intersections coincide, and V has (S) iff ∩_{xi != 0} P_xi = {0}.

In coordinates (basis M_1..M_k, B(xi, w) = (w^T M_s xi)_s in R^k): V has (S) iff the n-planes B(xi, R^n),
xi in RP^{n-1}, have no common nonzero vector. In matrix form (V^* = M_n / V^perp): V has (S) iff
∩_{xi != 0} (R^n xi^T + V^perp) = V^perp.

Proof. X in V is singular iff X xi = 0 for some xi != 0, iff beta_V(xi, w)(X) = 0 for all w and some
xi != 0. So S(V) is the union over xi of ann(P_xi), and span S(V) = sum over xi of ann(P_xi). Let
I = ∩_xi P_xi and choose a finite set F with ∩_{xi in F} P_xi = I (descending chains of subspaces
stabilize). Then

    ann(I) = sum_{xi in F} ann(P_xi)  ⊆  sum_{all xi} ann(P_xi)  ⊆  ann(I),

where the second inclusion holds because I ⊆ P_xi for every xi. So span S(V) = ann(I). The eta-version uses
left kernels (S(V) is also the union over eta of {X : eta^T X = 0}). ∎

Example: for V = R I + Skew_3 with basis (I, [e_1]x, [e_2]x, [e_3]x) one gets B(xi, w) = (xi.w, xi x w), and
B(xi, xi) = (|xi|^2, 0). So (1, 0, 0, 0) lies in every P_xi and V is not spanned. More generally, for
composition-algebra products restricted to imaginary subspaces, B(xi, -xi) = |xi|^2 . 1.

### 6.4 The case dim V = n+1. PROVED.
Let V have (N) with basis M_1..M_{n+1}. Let BB(xi) be the (n+1) x n matrix with rows (M_s xi)^T, and put
N_s(xi) := (-1)^s det(BB(xi) with row s deleted), a form of degree n. Then:
- S(V) = { t . sum_s N_s(xi) M_s : t in R, xi != 0 }, i.e. every singular element is a multiple of the
  explicit matrix X(xi) = sum_s N_s(xi) M_s, which kills xi;
- V has (S) iff N_1, ..., N_{n+1} are linearly independent in R[xi].

Proof. sum_s a_s M_s kills xi iff a^T BB(xi) = 0. By (F1), rank BB(xi) = n, so this left kernel is spanned by
N(xi) != 0. Indeed sum_s N_s BB_{sj} = -det[column j of BB | BB] = 0 by Laplace expansion along a repeated
column. Hence span S(V) = R^{n+1} iff no c != 0 has c . N(xi) = 0 identically. ∎

### 6.5 Structure of non-spanned (N)-spaces. PROVED.
If V has (N) and is not spanned, then for every M in V of rank n-1, T_M is contained in Sing, i.e. the
linear form l_M = eta^T(.)xi divides det|_V (contrapositive of Lemma 5). det|_V is not identically zero and
has degree n, so the hyperplanes T_M (M in V of rank n-1) take at most n distinct values. (For odd n they
all equal S(V), by 6.2.)

### 6.6 Explicit spaces. PROVED unless stated otherwise.

**(a) n in {2, 4, 8}: V = {L_x : x in A} + R E_11**, where A in {C, H, O}, L_x is the matrix of y -> xy in
an orthonormal basis e_0 = 1, e_1, ..., and E_11 is the matrix unit at the position of e_0.
- (N): |xy| = |x||y|.
- Proof of (S): L_x^T L_x = |x|^2 I by polarization of |xy| = |x||y|, so det L_x = +-|x|^n. Since
  A \ {0} is connected (n >= 2) and det L_1 = 1, det L_x = |x|^n, and
  adj L_x = det(L_x) L_x^{-1} = |x|^{n-2} L_x^T. The (e_0, e_0) entry of L_x^T is <1, x . 1> = Re x, so by
  (F6) det(L_x + t E_11) = |x|^n + t |x|^{n-2} Re(x).
- S(V) = R E_11 ∪ { L_x - (|x|^2 / Re x) E_11 : Re x != 0 }.
- Explicit singular basis: E_11, I - E_11, and L_{1+e_i} - 2 E_11 (i = 1..n-1).
- For n = 2 this is V = {X in M_2 : X_12 + X_21 = 0} with the singular basis E_11, E_22,
  [[-1,-1],[1,1]]. This gives r(2) = 3; likewise r(4) = 5 and r(8) = 9 explicitly.

**(b) The family V_n(eps), 3 <= n <= 7; (S) by hand for n in {3, 5, 7}.** Let x be the octonionic cross
product on Im O = R^7 (orthonormal
e_1..e_7, Cayley-Dickson labeling (a,b)(c,d) = (ac - dbar b, da + b cbar); then e_1 e_2 = e_3,
e_1 e_4 = e_5, e_1 e_6 = -e_7, e_2 e_1 = -e_3). Take W = span(e_1..e_n), identified with R^n. For s in R^7
let C_s in M_n be given by eta^T C_s xi = <s, xi x eta> for xi, eta in W; then C_s is skew and
C_s xi = proj_W(s x xi). Put

    V_n(eps) := { a I + C_s - eps s_2 E_11 : a in R, s in R^7 }

(for n = 3 only s in span(e_1, e_2, e_3) matters).
- dim V_3(eps) = 4, and dim V_n(eps) = 8 for n >= 5 (verified exactly by the script).
- (N) for |eps| < 2 (every n from 3 to 7): eta^T X xi = a <xi,eta> + <s, xi x eta - eps xi_1 eta_1 e_2>
  vanishes for all (a, s) in R x R^7 iff xi ⊥ eta and xi x eta = eps xi_1 eta_1 e_2 (an equation in R^7).
  But for orthogonal nonzero xi, eta we have |xi x eta| = |xi||eta|, while
  |xi_1 eta_1| <= |xi||eta|/2 (orthonormal u, w satisfy u_1^2 + w_1^2 <= 1).
- (S) for 0 < |eps| < 2 and n in {3, 5, 7}:
  - M := C_{e_1} has kernel = cokernel = R e_1 on W, because e_1 x pairs (2,3), (4,5), (6,7) inside W for
    n = 3, 5, 7. So M has rank n-1.
  - Y := C_{e_2} + eps(I - E_11) lies in V_n(eps) (take a = eps, s = e_2) and Y_11 = 0.
  - Y is invertible: if Y xi = 0 then 0 = xi^T Y xi = eps(|xi|^2 - xi_1^2), so xi = c e_1, and then
    Y xi = c C_{e_2} e_1 = -c e_3, which forces c = 0.
  - Lemma 5 applies.
- So V_n(eps) realizes r(3) = 4, r(5) = 8 and r(7) = 8 in closed form (also certified exactly at
  eps = 1/2 by the script).

**(c) n = 3, eps = 1: an integer Bourgain-Brezis system.** Here V_3(1) = span(I, [e_1]x, [e_2]x - E_11,
[e_3]x), with [s]x v = s x v. Four singular matrices spanning it:

    L1 = [[0,0,0],[0,0,-1],[0,1,0]],     L2 = [[0,-1,0],[1,0,0],[0,0,0]],
    L3 = [[-1,0,1],[0,0,0],[-1,0,0]],    L4 = [[-1,-1,2],[1,1,-2],[-2,2,1]]   (row2 = -row1).

(5.29) holds. With B the bilinear map of the basis (I, [e_1]x, [e_2]x - E_11, [e_3]x),

    |B(xi,eta)|^2 = (xi.eta)^2 + (xi x eta)_1^2 + (xi x eta)_3^2 + ((xi x eta)_2 - xi_1 eta_1)^2,

which is an exact identity checked by the script. Its vanishing forces xi ⊥ eta and
xi x eta = xi_1 eta_1 e_2, which is impossible as in (b). NUMERICAL: the minimum of |B|^2 over 2e5 random
unit pairs is about 0.186.

**(d) n = 6: V_6(1/2).** (Here C_{e_1} has rank 4 = n-2, so the (S) argument of (b) does not apply.)
- (N): by (b), since |eps| = 1/2 < 2. Independently, the norm bound of Sec. 8 applies: the unperturbed
  basis (-I, C_{e_1}, ..., C_{e_7}) satisfies sum_s (eta^T M_s xi)^2 = |xi|^2 |eta|^2, and only one basis
  vector changes, by -(1/2) E_11, with squared norm 1/4 < 1.
- (S): Lemma 5 with
  - M := (1/2) E_11 - C_{e_1+...+e_6}, of rank 5, with ker M = ker M^T = R(0,1,1,0,0,1);
  - Y := M - C_{e_7}, which has det Y = 49 and eta^T Y xi = 0.

  Explicitly:

      M = [[1/2,1,-1,1,-1,0],[-1,0,1,1,0,-1],[1,-1,0,0,-1,1],[-1,-1,0,0,1,1],[1,0,1,-1,0,-1],[0,1,-1,-1,1,0]],
      Y = [[1/2,1,-1,1,-1,-1],[-1,0,1,1,1,-1],[1,-1,0,1,-1,1],[-1,-1,-1,0,1,1],[1,-1,1,-1,0,-1],[1,1,-1,-1,1,0]].

  (Exact check in the script; the kernel, cokernel and eta^T Y xi = 0 are easy to verify by hand.)
- So r(6) = 8 has an explicit witness.

**(e) Non-spanned starting points, and an (N)-space without rank-(n-1) elements.**
- Restricting O-multiplication to W ⊂ Im O (dim W = n <= 7) gives V_W = {a I + C_s}, which has (N). It is
  never spanned: every element with a != 0 has symmetric part a I, hence is invertible.
- For n = 6, every singular element of V_W is a singular 6x6 skew matrix, so it has rank <= 4 = n-2. Thus
  V_W is a minimal (dim 8 = 6#6) (N)-space in M_6 **with no element of rank 5**. Lemma 7 is therefore needed
  in general: the script uses it on exactly this space.

---------------------------------------------------------------------------------------------------------
## 7. FAILED routes (recorded so nobody retries them)

- **FAILED-1: moving only the transversal matrix.** In V = R A_0 + H with H contained in Sing (the odd case),
  replacing A_0 by A_0 + eps P with H fixed keeps the linear factor of H in det. Example:
  R(I + eps P) + Skew_3 stays non-spanned for small eps, because I + eps sym(P) + Skew_3 consists of
  matrices with positive definite symmetric part. One must move H itself; Lemma 8 moves exactly one vector
  of H, namely Z.
- **FAILED-2: changes of coordinates.** Replacing B by C o B o (S x T) with C in GL_k and S, T in GL_n maps
  ∩_xi B(xi, R^n) isomorphically, so it cannot turn a non-spanned space into a spanned one. In particular no
  restriction or reparametrization of a composition product to imaginary subspaces works (cf. NOTE Sec. 5).
- **FAILED-3 (as a proof of r(n) <= n#n + 1): adding an invertible matrix for odd n.** See the remark after
  Lemma 3.

---------------------------------------------------------------------------------------------------------
## 8. Exact-arithmetic illustration: code/alt/alt_perturb_certify.py

The script does not enter the proof; it is a sanity check of the construction. It uses sympy Rational
throughout. Its certificates are:
- (N): the starting basis satisfies the polynomial identity sum_s (eta^T M_s xi)^2 = |xi|^2 |eta|^2, and the
  final basis is M_s + D_s with sum_s ||D_s||_F^2 < 1. Then
  |B'(xi,eta)| >= |xi||eta| (1 - (sum ||D_s||_F^2)^{1/2}) > 0.
- (S): k independent rational singular elements, each killing an explicit rational xi.
- Lemma 5 data: M of rank n-1, and Y invertible with eta^T Y xi = 0.

Results (all exact, "ALL CERTIFICATES VALID"):
- A, B, C, D: the general construction (Lemmas 7 and 8) applied to the non-spanned spaces from H (n = 3,
  k = 4) and O (n = 5, 6, 7, k = 8):
  - n = 3, 5, 7: rank raising not needed; repair Case 2 used.
  - n = 6: rank raising USED (the singular element found had rank 4), after which Case 1 applies.
  - The output spaces have (N) (sum ||D||^2 between about 1.6e-8 and 1e-6), dimension k, and (S).
- E: {L_x} + R E_11 for n = 2, 4, 8, with (S) and the explicit singular basis.
- F: V_n(1/2) for n = 3, 5, 6, 7 (sum ||D||^2 = 1/4), with (S).
- G: the n = 3 integer system (singularity, span, SOS identity), plus the NUMERICAL minimum.
- H: the n = 6 Lemma-5 certificate of Sec. 6.6(d).

Stress test away from octonions: code/alt/alt_stress_random.py -> alt_stress_random.out (about 5 min).
- Inputs: random V = R I + H with H a random integer (k-1)-dimensional subspace of Skew_n; three trials for
  (n, k) = (5, 8) and two for (n, k) = (9, 16). Such V are never spanned (symmetric part a I).
- Exact: Lemma 8 Case 2 is used in every trial, and the dimension, the Lemma-5 data and (S) of the output are
  certified exactly.
- NUMERICAL: the (N)-margins m(V_0) and m(V_2) agree to about 3 digits and lie between 6e-4 and 0.12
  (multistart minimization of min_xi lambda_min(sum_s (M_s xi)(M_s xi)^T) in an orthonormalized basis).

---------------------------------------------------------------------------------------------------------
## 9. Audit guide: critical steps

1. **Lemma 4, Step 3.** Euler's identity puts x_0 in T, and the t^d-coefficient of f(x_0 + t y) is f(y).
   Without homogeneity one would need the affine tangent hyperplane x_0 + T; here f = det|_V is
   homogeneous of degree n.
2. **(F5).** For rank n-1, adj(M) = c xi eta^T with c != 0, so (N) makes M a smooth point. This is the only
   place where (N) enters Lemma 5.
3. **Lemma 8(i).** Density of the rank-(n-1) locus in T needs T contained in Sing (Case 2) and M in T. The
   contradiction uses a vector eta' orthogonal to A_1 xi, which needs n >= 2.
4. **Lemma 8(iv).** The identity eta^T Y_eps xi = 0 is exact, not first-order. The first-order expansion of
   det Y_eps uses (*) to make the eps-coefficient equal c_Z != 0. E is arbitrary in M_n; only Z - eps E is
   placed in the new space.
5. **Lemma 6.** Openness of (N), and the fact that both perturbations are small.
6. **Theorem 10.** k - n#n is 0 or 1, and k <= n^2.

Smallest missing lemma: none. The proof of T1 above is complete, pending the audit and blind
reconstruction required by PROTOCOL.md.

Not used anywhere in T1: Bertini-type theorems, semialgebraic dimension theory, classification of spaces of
singular or bounded-rank matrices, topology (Hopf, Adams, Bott-Milnor are used only in Corollary 11 to name
the n with n#n = n), and any numerical value of n#n.

Not attempted: T2 (rectangular l*(n,m)). Its translation into matrix spaces is not in the sections of
NOTE.md I was allowed to read.
