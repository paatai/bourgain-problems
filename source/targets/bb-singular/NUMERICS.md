# bb-singular: NUMERICS (computation worker, first pass, 2026-12-05 ~12:30-14:15 PT)

Role: COMPUTATION.  Independence: written without reading `code/bb_certify_standalone.py`,
`code/r3certify.py` or `STATUS.md`; only `NOTE.md` Sections 1-3 were used.  All code is in
`targets/bb-singular/code/numerics/`; the one-command reproduction is `sh code/numerics/run_all.sh`
(about 1 minute).  Tags: **EXACT** = verified by exact rational / integer arithmetic (no floating point
in the verification), still subject to the audit rules of PROTOCOL.md; **NUMERICAL** = floating point,
evidence only.  Lower bounds are classical theorems, not computations.

## 0. Results

| n | claimed r(n) | certified upper bound (EXACT) | lower bound max(n+1, n o n) (theory) | conclusion |
|---|---|---|---|---|
| 2 | 3 | 3 | 3 | r(2) = 3 |
| 3 | 4 | 4 | 4 | r(3) = 4 |
| 4 | 5 | 5 | 5 | r(4) = 5 |
| 5 | 8 | 8 | 8 | r(5) = 8 |
| 6 | 8 | 8 | 8 | r(6) = 8 |
| 7 | 8 | 8 | 8 | r(7) = 8 |
| 8 | 9 | 9 | 9 | r(8) = 9 |
| 9 | 16 | 16 | 16 | r(9) = 16 |
| 10 | (not in table) | **16** | 16 | **r(10) = 16** |

- No discrepancy with the claimed table r(2..9) = 3,4,5,8,8,8,9,16: every value is certified as an
  upper bound and equals the lower bound.
- n = 10 (new, beyond the claimed table): r(10) <= 16 certified, so r(10) = 16 (lower bound: r(10) >= 10#10
  >= 10 o 10 = 16).  This agrees with T1, since 10#10 = 16 follows from the exact normed [10,10,16] map of
  Section 3.4 together with Hopf-Stiefel.
- (N) was verified for every n by two independent exact mechanisms (Sections 1, 2.1): the witness-based
  certifier and the witness-free Gram-matrix test; and by a third one, the witness-free box method, for
  n = 2..9 (Sections 2.2, 2.3; too slow for n = 10).  The facts det = 0 and rank = r were checked with my
  own exact routines and again with sympy's (Section 7).
- The lower bounds used: (i) a system with (5.29) gives a nonsingular bilinear map
  R^n x R^n -> R^r, so r >= n#n >= n o n by the Hopf-Stiefel theorem (H. Hopf, Comment. Math. Helv. 13
  (1940/41); E. Stiefel, same volume); (ii) an n-dimensional space with (N) has no nonzero singular element
  (for xi != 0 the map eta -> B(xi,eta) is onto R^n, so N_c xi = 0 forces c = 0), hence r >= n+1.

## 1. Certifier (method A): `code/numerics/certify.py`

Input is a JSON certificate (`code/numerics/certs/r_nNN.json`) with rational n x n matrices M^1..M^r (the
system, all integer matrices here), optional kernel vectors, and a witness (N^1..N^R, A, B, W).  Arithmetic:
`fractions.Fraction` and Python integers only; floats in the input are rejected (`exact_la.Q`).

- (S) det M^t = 0 for every t: fraction-free Bareiss determinant of the integer-scaled matrix; in addition
  the explicit integer kernel vector x_t with M^t x_t = 0, x_t != 0 is checked.
- (I) rank of the r x n^2 matrix of the vectorised M^t equals r (exact RREF).
- (N) "normed reference + perturbation bound".  Checked exactly:
  (a) sum_s (eta^T N^s xi)^2 = (xi^T A xi)(eta^T B eta) as a polynomial identity, through its polarized form
      sum_s (N^s[:,i] N^s[:,k]^T + N^s[:,k] N^s[:,i]^T) = 2 A_ik B for all i <= k (all certificates use A = B = I);
  (b) xi^T A xi >= a|xi|^2 and eta^T B eta >= b|eta|^2: for general A, B checked as A - aI > 0, B - bI > 0
      (Sylvester's criterion); all certificates here use A = B = I with a = b = 1, where (b) is trivial;
  (c) with P^s = sum_t W_st M^t and E^s = P^s - N^s: abI - sum_s E^sT E^s > 0 (or abI - sum_s E^s E^sT > 0),
      Sylvester's criterion by fraction-free elimination.

  Why (a)-(c) give (N): write B_X(xi,eta) = (eta^T X^s xi)_s.  For unit xi, eta: |B_N|^2 >= ab, and by
  Cauchy-Schwarz |B_E|^2 = sum_s (eta^T E^s xi)^2 <= xi^T (sum_s E^sT E^s) xi < ab.  So B_P = B_N + B_E != 0, and
  since B_P(xi,eta) = W B_M(xi,eta), also B_M(xi,eta) != 0.  No invertibility of W is needed.

Output (`code/numerics/certify_run.out`, rerun 14:00 PT): `ALL VALID`, i.e. for n = 2..10, (S), (I),
(N.a), (N.b), (N.c) all OK.  In every certificate either E = 0 exactly (n = 2,4,5,6,8,9) or E has a single
nonzero entry -1/2 (n = 3,7,10), so tr(sum E^T E) = 1/4 and I - sum E^T E has smallest eigenvalue 3/4.

Self-tests (`code/numerics/test_certifier.py`, output `test_certifier.out`: `ALL TESTS PASSED`): det, rank and
positive definiteness agree with sympy on 300 random rational matrices; every reference identity is
re-verified by full symbolic expansion in sympy; mutated certificates (one entry of M changed, the
reference N altered, a repeated matrix, W scaled by 3, a float entry) are rejected; families that violate (N)
(a common kernel vector; span(Skew_3, diag(1,1,0)), whose orthogonal complement contains e_3 e_3^T) are
never accepted (200 random witnesses each).

## 2. Witness-free checks of (N) (use only the matrices M)

### 2.1 Gram-matrix test (method B): `code/numerics/sos_check.py` (EXACT)
Let A(xi) = [M^1 xi | ... | M^r xi] (n x r).  For any symmetric r x r matrix K,
F(xi,v) = v^T A(xi) K A(xi)^T v = (xi (x) v)^T TT (xi (x) v), where TT is the n^2 x n^2 matrix with blocks
T_jk = (A(e_j) K A(e_k)^T + A(e_k) K A(e_j)^T)/2.  If TT > 0 then F(xi,v) > 0 for all nonzero xi, v, hence
A(xi)^T v = (v^T M^t xi)_t != 0, which is (N).  K is chosen by exact rational least squares (sympy
DomainMatrix over QQ) so that A(xi) K A(xi)^T ~ |xi|^2 I, then rounded to the grid 2^-24 (any K is
admissible, so neither the solver nor the rounding enters the proof).  TT > 0 is tested by Sylvester's
criterion with my own integer Bareiss routine and again with sympy's LDL^T (Section 7).
Output `sos_run.out`: TT > 0 for all n = 2..10; moreover TT - mu I > 0 with mu = 1/2 (n = 2,3,4,5,6,8,9),
mu = 1/8 (n = 7), mu = 1/4 (n = 10), i.e. F >= mu |xi|^2 |v|^2.  `ALL (N) CERTIFIED BY GRAM MATRIX`.

### 2.2 Box method (method C): `code/numerics/bnb_check.py` (EXACT)
By homogeneity and Q(-xi) = Q(xi) it suffices to show Q(xi) > 0 on the n cube faces {xi_f = 1, |xi_j| <= 1};
on a box xi = xi0 + delta, |delta_j| <= h_j,
Q(xi) = A(xi) K A(xi)^T = Q0 + sum_j delta_j S_j + sum_jk delta_j delta_k T_jk is bounded below by
Gershgorin bounds and an exact one-variable minimisation (formula in the file header); a box is accepted
when the lower bound is > 0, otherwise it is bisected.  Same K as in 2.1.
Output `bnb_run.out`: n = 2,3,4,5,6,8,9 certified with a single box per face (n boxes, no bisection).
`ALL (N) CERTIFIED BY BRANCH-AND-BOUND` for these n.

### 2.3 Box method for the perturbed n = 7, 10 families
With Gershgorin bounds on the cross terms T_jk (j != k), the perturbed families need many boxes (the
cross-term matrix has row sums ~1.1-1.3, above the diagonal lower bounds 0.56-0.99).
n = 7: certified, `bnb_run_n07.out`: 7 faces, 358731 boxes, maximal bisection depth 23, smallest accepted
lower bound 7.9e-7 (> 0, exact), 399 s.  `ALL (N) CERTIFIED BY BRANCH-AND-BOUND`.
n = 10: not attempted to completion (9 free coordinates; extrapolating from n = 7 this needs far more boxes
than is reasonable in pure Python on a shared machine).  This is a limitation of method C only; methods A
and B certify n = 10.

## 3. Constructions (`code/numerics/construct.py`, `code/numerics/algebras.py`)

Conventions: f_s(xi, eta) = eta^T N^s xi.  Cayley-Dickson product (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))
on R^(2^k); for k <= 3 (C, H, O) the composition identity is verified exactly.  Singular elements of
V = span(P^s) are produced as P_c = sum_s c_s P^s with P_c x = 0 for small integer x (c in the exact
nullspace of [P^1 x | ... | P^r x]); r of them with independent c are kept, scaled to primitive integer
matrices, and W = C^-1 so that W M = P.

### 3.1 n = 2, 4, 8 (r = n+1): enlarged division algebras (EXACT; E = 0)
V = span(L_{e_0}, ..., L_{e_{n-1}}, E_11), L = left multiplication in C, H, O.  Singular basis
M^1 = E_11, M^2 = E_11 - I, M^{i+2} = 2E_11 - I + L_{e_i} (i = 1..n-1), kernels e_2, e_1, e_1 + e_{i+1}.
Reason: det(E_11 + L_c) = det L_c + adj(L_c)_11 = |c|^{n-2}(|c|^2 + c_0) vanishes at c = -1 and at
c = (-1 + e_i)/2.  (N) holds already for span(L_{e_p}) (normed), witness W: I = M^1 - M^2,
L_{e_i} = M^{i+2} - M^1 - M^2.  For n = 2 the system is
M^1 = [[1,0],[0,0]], M^2 = [[0,0],[0,-1]], M^3 = [[1,-1],[1,-1]]
(directly: xi_1 eta_1 = xi_2 eta_2 = (eta_1 + eta_2)(xi_1 - xi_2) = 0 forces xi = 0 or eta = 0).

### 3.2 n = 3, 7 (r = n+1 = 4, 8): Im x Im products, one entry perturbed (EXACT)
Reference N = quaternion (octonion) product restricted to Im H x Im H (Im O x Im O); its singular set is a
hyperplane (Section 5).  P = N except P^s[p][q] = N^s[p][q] - 1/2 for one entry: (s,p,q) = (2,0,1) for
n = 3 and (5,1,3) for n = 7 (0-based; s = output coordinate, p = eta index, q = xi index).  Then
B_P(xi,eta) = B_N(xi,eta) - (1/2) eta_p xi_q e_s, so |B_P| >= |xi||eta| - |xi||eta|/2 > 0: (N) is immediate.
The perturbed spaces are spanned by singular elements.  The n = 3 system (integer):
M^1 = [[0,0,0],[0,0,-1],[0,1,0]], M^2 = [[0,0,2],[-1,0,0],[-2,0,0]], M^3 = [[0,-1,0],[1,0,0],[0,0,0]],
M^4 = [[-1,1,-4],[1,-1,4],[4,-4,-1]], kernels (1,0,0), (0,1,0), (0,0,1), (1,1,0); with
N^1 = -I, N^2 = M^1, N^3 = [[0,0,1],[0,0,0],[-1,0,0]], N^4 = M^3 one checks by hand
4M^1 + 2M^2 + M^3 + M^4 = -I = N^1 and (M^2 + M^3)/2 = N^3 - (1/2)E_12, so W = [[4,2,1,1],[1,0,0,0],[0,1/2,1/2,0],[0,0,1,0]].
For n = 7 the eight integer 7 x 7 matrices have entries of absolute value <= 20 (`certs/r_n07.json`).

### 3.3 n = 5, 6 (r = 8): octonion product on rational orthonormal subspaces (EXACT; E = 0)
f(xi, eta) = (U1 xi)(U2 eta) in O with U1 = <e_0..e_{n-1}>, U2 = <e_1..e_{n-1}, (3e_0 + 4e_7)/5> (orthonormal,
rational), so the reference is exactly normed and needs no perturbation; its singular elements span V
(exact, Section 5).  Kernel vectors are standard basis vectors; matrix entries have absolute value <= 5.
(The coordinate choice U2 = <e_0..e_{n-1}> does NOT work: singular span of codimension 1 for n = 5, 2 for n = 6.)

### 3.4 The normed [10,10,16] map and n = 9 (r = 16; EXACT; E = 0)
f((a,al),(b,be)) = (ab - conj(be) al, be a + al conj(b)), a, b in O, al, be in C = <e_0, e_1> in O;
xi = (a_0..a_7, al_0, al_1), eta = (b_0..b_7, be_0, be_1).  Normed: the cross term in |f|^2 equals
2<a, conj(be)(al conj(b)) - (conj(be) al) conj(b)>, which vanishes because conj(be), al lie in R[e_1] and the
subalgebra generated by e_1 and b is associative (Artin).  The identity is verified exactly (polarized form)
and by full symbolic expansion.  This gives 10#10 <= 16 (and 9#9 <= 16), hence 10#10 = 9#9 = 16 with Hopf-Stiefel.
n = 9: drop xi_0 and eta_2 (coordinate restriction, still exactly normed); its singular elements span V
(exact).  The sixteen 9 x 9 matrices of `certs/r_n09.json` have entries in {-1, 0, 1}.

## 4. n = 10 outcome

**r(10) = 16.**  The unperturbed [10,10,16] space is NOT spanned by singular elements (exact: its singular
elements span a subspace of dimension 14, Section 5).  Perturbing one entry,
f'(xi,eta) = f(xi,eta) - (1/2) xi_6 eta_2 e_10 (0-based: output coordinate 10, xi index 6, eta index 2),
gives (N) by |f'| >= |xi||eta|/2 and a 16-dimensional space spanned by singular elements:
`certs/r_n10.json` lists 16 integer 10 x 10 matrices (entries of absolute value <= 4), each with an integer
kernel vector, of rank 16 as a family.  Methods A and B and the sympy recheck all pass
(Gram matrix: TT - I/4 > 0).  Thus T1 holds at n = 10 (as an exact computation plus Hopf-Stiefel).
Generic single-entry perturbations of size 1/2 work for 4 of 6 random trials (`explore_perturb.out`).

## 5. Exact structural facts about the unperturbed normed families (`span_dim_exact.py`, `rank_profile.py`)

For an exactly normed family, span(singular set)^perp = {l : (A_j^T A_k + A_k^T A_j) l = 2 delta_jk l for all
j <= k} (A_j = [N^1 e_j | ... | N^r e_j]; because A_x A_x^T = |x|^2 I, A_x^T A_x / |x|^2 is the projector onto
rowspace A_x and l is in every rowspace A_x iff A_x^T A_x l = |x|^2 l).  Exact output (`span_dim_exact.out`):

| normed family | r | dim span(singular elements) |
|---|---|---|
| quaternion Im H x Im H (n=3) | 4 | 3 (codim 1) |
| octonion <e0..e4> x <e0..e4> (n=5) | 8 | 7 (codim 1) |
| octonion <e0..e5> x <e0..e5> (n=6) | 8 | 6 (codim 2) |
| octonion <e0..e6> x <e0..e6>, and Im O x Im O (n=7) | 8 | 7 (codim 1) |
| octonion <e0..e4> x <e1..e4,(3e0+4e7)/5> (n=5, used) | 8 | 8 (spanned) |
| octonion <e0..e5> x <e1..e5,(3e0+4e7)/5> (n=6, used) | 8 | 8 (spanned) |
| [10,10,16] map (n=10) | 16 | 14 (codim 2) |
| [9,9,16] coordinate restrictions of it, 100 choices | 16 | 16 in 80 cases, 15 in 20 cases |

The 20 non-spanned [9,9,16] restrictions are exactly those dropping xi_i and eta_j with i, j in one of the
pairs {0,1}, {2,3}, {4,5}, {6,7}, {8,9}.

Remark for the T1 audit (step (iii) of the NOTE's sketch).  If V has (N) and contains a singular Y of rank
n-1, then d(det|V)_Y (B -> c w^T B v) is nonzero on V, so the zero set of det|V contains a smooth hypersurface
piece; therefore, when the singular set lies in a subspace of codimension >= 2, all singular elements have
rank <= n-2.  Exact samples confirm this (`rank_profile.out`): 25 of 25 random singular elements have rank
4 in the octonion n = 6 coordinate family and rank 8 in the [10,10,16] family, while in the certified
families they have rank n-1 (n = 6: 25 of 25; n = 10: 23 of 25, the other 2 rank 8).  So there are (N)-spaces
of dimension d = max(n#n, n+1) > n (n = 6, d = 8; n = 10, d = 16) with no singular element of rank n-1 and
with det|V of constant sign: the transversality input of step (iii) cannot be dropped (consistent with the
NOTE, which uses (ii) there).

## 6. Hopf-Stiefel numbers (`hopf_stiefel.py`, output `hopf_stiefel.out`; EXACT)

n o n = min{k : C(k,i) even for k-n < i < n}, computed (1) from the definition with exact binomials,
(2) with Lucas' theorem, (3) from the closed form n o n = 2^ceil(log2 n) (proof in the script header:
(x+y)^(2^m) = x^(2^m) + y^(2^m) kills F_2[x,y]/(x^n,y^n) when 2^m >= n; if 2^m < n <= k < 2^(m+1) then
i = 2^m has k-n < i < n and C(k,2^m) odd).  All three agree for 2 <= n <= 40:

| n | 2 | 3-4 | 5-8 | 9-16 | 17-32 | 33-40 |
|---|---|---|---|---|---|---|
| n o n | 2 | 4 | 8 | 16 | 32 | 64 |

Lower bound max(n+1, n o n) for r(n): n=2..10: 3,4,5,8,8,8,9,16,16; n=11..15: 16; n=16: 17;
n=17..31: 32; n=32: 33; n=33..40: 64.  Bourgain-Brezis upper bound 2n-1 for comparison: for n = 2^m + 1 the
two bounds differ by one (e.g. n = 17: 32 <= r(17) <= 33).  Upper bounds certified here only for n <= 10.
(Values of n#n beyond n = 10 are not used or claimed here.)

## 7. Second implementation of the exact checks (`sympy_recheck.py`, output `sympy_recheck.out`)

Using sympy's own Matrix.det, Matrix.rank and LDLdecomposition: det M^t = 0, rank = r, the polarized
identity, I - sum E^T E > 0 (method A) and TT > 0 (method B) for all nine certificates:
`SYMPY RECHECK: ALL OK`.

## 8. What is only NUMERICAL

- `numerical_sanity.out` (floating point): min over the product of spheres of |B_P| for P = W M is about
  1.000000 for the exactly normed families and 0.780776 (n = 3, 10), 0.693375 (n = 7) for the perturbed ones,
  consistent with the certified lower bounds 1 and 1/2.
- A floating-point eigenvalue diagnostic of TT (smallest eigenvalue about 0.64, 0.24, 1.0, 0.43 for
  n = 3, 7, 8, 10) was used only to choose method B; it is superseded by the exact tests of Section 2.1.
- `explore_spans.py` / `explore_perturb.py`: exact ranks of the singular elements found from finitely many
  sampled kernel vectors (lower bounds for the dimension of the span); the codimension values are made exact
  by `span_dim_exact.py`; the statement that random single-entry perturbations "usually" give spanning
  spaces is empirical.

## 9. Trust base and audit notes

- Exactness: Python integers and fractions.Fraction (exact); my own routines in `exact_la.py`
  (Bareiss determinant, RREF rank, Sylvester criterion), cross-checked by sympy (Section 7 and tests).
- In method B, sympy and the dyadic rounding only choose K; any K is admissible.  In method A the witness
  (N, W) is data; the certifier recomputes every condition from the JSON.
- The certificates are deterministic outputs of `construct.py` (sha256 identical on rerun).
- Each conclusion r(n) = value combines the certified upper bound with the two classical lower bounds of
  Section 0; the computations prove nothing about n >= 11.

## 10. File index (`targets/bb-singular/code/numerics/`)

- `exact_la.py` exact linear algebra; `algebras.py` Cayley-Dickson algebras and the normed maps;
  `singular_tools.py` singular elements from kernel vectors; `construct.py` builds `certs/r_n02..r_n10.json`.
- `certify.py` method A; `sos_check.py` method B; `bnb_check.py` method C; `sympy_recheck.py` second
  implementation; `test_certifier.py` self-tests.
- `span_dim_exact.py`, `rank_profile.py` structural facts (Section 5); `hopf_stiefel.py` (Section 6);
  `numerical_sanity.py` (NUMERICAL); `explore_spans.py`, `explore_perturb.py` (exploration).
- Outputs: `*.out` next to each script; `run_all.sh` regenerates all of them except `bnb_run_n07.out`
  (slow; command in the script).
