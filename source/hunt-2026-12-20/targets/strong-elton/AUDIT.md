# strong-elton (P371 = Bourgain-Lewko Problem 10.5): hostile audit of CONSTRUCTOR.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file:** `targets/strong-elton/CONSTRUCTOR.md` (483 lines, 44,134 bytes).
- **SHA-256:** `d008c90b7f9739d4e6c4cb2cdc2689053fb2b9c0f1f2e8df3d918d9a6c46067d`, taken at 04:49 UTC. The file still
  had this hash at 05:34 UTC, after this report was written.
- **Scripts audited:** `sanity_check_L1.py` (SHA-256 `408d4186...`) and `sanity_check_chain.py` (`86cd5850...`), with
  their recorded outputs.
- **Not audited:** `NOTE.md`, `LOG.md`, `CONSTRUCTOR2.md`.
- **Question:** `problems/p371-e2-strongelton-partition-problem-bl-problem/problem.tex`.
- **My files:** scripts and outputs in `audit/`, downloads in `audit/refs/`. The `.out` files are ignored by git, so
  the numbers that matter are repeated here. I ran no git command and posted nothing.

Notation, as in the claim. |l|_1 = sum |l_i|, and eps_i are independent uniform signs. RS_gamma is the hypothesis
gamma |l|_1 <= E||sum l_i eps_i x_i|| for all scalars l. A set A is beta-good if ||sum_A l_i x_i|| >= beta sum_A |l_i|
for all scalars l. [n] = {1,...,n}.

## 0. Result

**Overall verdict: VALID WITH MINOR FIXES.** I checked every step of every proof and found no error. The fixes concern
credit, the novelty statement and some wording in CONSTRUCTOR's Section 7. No proof has to change.

| Result | Verdict |
|---|---|
| Theorem 1 (systems in L_1) | VALID WITH MINOR FIXES (credit to Dor and Rosenthal; novelty line) |
| Corollary 2 (spans that embed into L_1) | VALID WITH MINOR FIXES (same, and the distortion d must appear in the summary) |
| Proposition 3 (order gamma^{-2} is needed) | VALID; n copies of one vector show it more simply and with a better constant |
| Proposition 4 (gamma > 1/2 in L_1) | VALID; it also holds for complex scalars |
| Proposition 6 (L_1-minorants) | VALID; asymptotic, and it excludes only one minorant for the whole system |
| Propositions 9, 11, 12, 13 | VALID as stated; each assumes more than RS_gamma |
| Remarks 5, 7, 8, 14 | correct as stated |
| Remark 10 (characters) | correct, given Rider's theorem |
| Section 7 (what is settled) | the first bullet needs rewording, and two smaller remarks (steps 38, 41, 42) |
| Section 8 (obstacles) | the two items marked "proved" are correct; the rest is heuristic and labelled so |

**The three most serious issues**

1. **Credit and novelty.** Every ingredient of Theorem 1 was known. Lemma A (with the same proof) and Lemma B are due
   to L. E. Dor, 1975. The key estimate of Section 5 is in a 1970 paper of H. P. Rosenthal. Lemma C is the l_1^n
   matrix splitting of Bourgain and K. Ball. The claim credits only Lemma C. Put together, these results give Theorem
   1 in a few lines, with slightly better constants (5.1 below). I did not find the theorem itself in print. I did
   find the version with one subset of proportional size, as a textbook exercise, and the partition version for
   translates of one function.
2. **Scope.** The theorem concerns L_1 only. The full problem is equivalent to the case X = C(K), and Theorem 1 and
   Corollary 2 say nothing about that case or about Problem 10.4 (P370). P371 must stay OPEN.
3. **CONSTRUCTOR's Section 7 draws the boundary in the wrong place.** It says that 10.5 is settled "for spaces whose
   relevant span embeds isomorphically into L_1". Every n-dimensional space does so with some distortion (at most
   sqrt(n), through l_2^n), so the sentence needs a bound on the distortion. In the other direction, its list of what
   remains open is too long: the same proof seems to cover all Banach lattices of finite cotype (remark S1 in the
   Appendix; mine, unreviewed).

**Is Theorem 1 + Corollary 2 a genuine new case of 10.5?** It is a correct and, as far as I could find, unrecorded
positive answer to 10.5 for systems whose span embeds into L_1 with bounded distortion, but it follows quickly from
known theorems in a class where the real difficulty is absent, so I would record it as a modest special case and not
as qualitative progress on Problem 10.5.

**May it be recorded?** Yes, with credit and with its scope. Suggested wording:

> Special case (AI-generated, audited once, unrefereed). For X = L_1(mu), and more generally when span{x_i} embeds
> into some L_1(mu) with distortion at most d, the answer to 10.5 is yes, with M = ceil(8d^2/gamma^2) and beta =
> gamma^2/(4d^3). The proof combines results of Dor (1975) and Rosenthal (1970) with the l_1^n matrix splitting of
> Bourgain and K. Ball. The general problem, which is equivalent to the case X = C(K), is open.

## 1. Claim as stated

Quoted from CONSTRUCTOR.md, Section 1.

> **Theorem 1 (L1 case).** Let (Omega, mu) be a measure space and x_1..x_n in L_1(mu) with ||x_i||_1 = 1, satisfying
> RS_gamma for some gamma in (0,1]. Then [n] can be partitioned into at most ceil(8/gamma^2) sets A, each satisfying
> ||sum_{i in A} l_i x_i||_1 >= (gamma^2/4) * sum_{i in A} |l_i| for all scalars l. (By Proposition 3 the order
> gamma^{-2} of the number of sets is optimal.)

> **Corollary 2 (subspaces of L1).** Let X be a Banach space and x_1..x_n unit vectors in X satisfying RS_gamma.
> Suppose there is a linear map T: span{x_i} -> L_1(mu) with ||y|| <= ||Ty|| <= d||y|| for all y in span{x_i}. Then
> [n] can be partitioned into at most ceil(8d^2/gamma^2) sets, each gamma^2/(4d^3)-good in X. In particular the
> conclusion of 10.5 holds, with M and beta depending only on gamma, whenever span{x_i} is isometric to a subspace of
> L_1 (for real scalars: whenever the body K = {(f(x_i))_{i<=n} : f in B_{X*}} in R^n is a zonoid), e.g. whenever X
> is isometric to a subspace of L_1.

The file calls itself a PARTIAL-CLAIM. It says about novelty: "not found in the sources checked [...] It is
elementary, so it may be known to experts." The other statements (Propositions 3, 4, 6, 9, 11, 12, 13 and Remarks 5,
7, 8, 10, 14) are named where they are checked in Section 3 below.

## 2. Does it answer the sheet's question

### 2.1 Side by side

Problem 10.5, verbatim from the sheet:

> "Let $x_1,x_2,\ldots,x_n$ be a set of unit vectors in a Banach space $X$. Assume that
> $$ \gamma \sum_{i=1}^{n}|\lambda_i| \leq \int \left|\left| \sum_{i=1}^{n} \lambda_i r_i(\omega) x_i \right|\right|d\omega $$
> for all scalar sequences $\{\lambda_i\}$ and $\gamma>0$. Does there exists a $M:=M(\gamma)$ and
> $\beta:=\beta(\gamma)>0$ such that $\{1,2,\ldots,n\}$ may be partitioned into $M$ sets $\{A_j\}_{j=1}^M$ such that
> $$\beta \sum_{i \in A_j}|\lambda_i| \leq  \left|\left| \sum_{i\in A_j} \lambda_i x_i \right|\right|?$$"

The sheet agrees with the arXiv TeX and with the published version (Ann. Inst. Fourier 67 (2017), pp. 1348-1349),
where the problem has the same number.

| | Problem 10.5 | Theorem 1 | Corollary 2 |
|---|---|---|---|
| Space | every Banach space X | X = L_1(mu), mu arbitrary | any X, but span{x_i} embeds into some L_1(mu) with distortion d |
| Vectors | n unit vectors, n arbitrary | same | same |
| Hypothesis | lower bound gamma sum abs(l_i) for the Rademacher average, for all scalars l | same (RS_gamma) | same |
| Conclusion | partition into M sets that are beta-good | same, M = ceil(8/gamma^2), beta = gamma^2/4 | same, M = ceil(8d^2/gamma^2), beta = gamma^2/(4d^3) |
| M and beta depend on | gamma only | gamma only | gamma and d |
| Scalars | not specified | real or complex | real or complex |

### 2.2 What is settled

- Theorem 1 answers 10.5 positively for X = L_1(mu). Hypothesis, normalisation and conclusion are exactly those of
  10.5.
- Corollary 2 with d = 1 covers all subspaces of L_1. For d > 1 it covers a class of systems with a fixed bound on d,
  and the constants then depend on d as well.
- Iterating the Elton-Pajor theorem gives O_gamma(log n) good sets in every Banach space (deep status,
  `targets/sidon-union/STATUS.md`). In L_1 the theorem replaces this by a number that does not depend on n.

### 2.3 What is not settled

- Every Banach space embeds isometrically into some C(K). So 10.5 for the spaces C(K), or for all l_infinity^N with
  constants independent of N, is the full problem. Theorem 1 gives no information there.
- L_1 is a favourable case because its norm is additive over pieces of the measure space: different indices can be
  tested on different pieces. In C(K) a single point has to test a whole set A. CONSTRUCTOR says this correctly in its
  Section 7.
- Nothing follows for Problem 10.4 (P370), which concerns the L_infinity norm. CONSTRUCTOR says this too.
- Propositions 9, 11, 12 and 13 do treat systems in C(K). They assume a lower bound on a density or a volume, or a
  Lipschitz condition. RS_gamma does not imply these assumptions, so none of the four settles 10.5 for a class of
  spaces.

## 3. Step-by-step check

### Theorem 1

1. **Lemma A (maximal function). OK.** For fixed t, E|sum eps_i c_i(t)| <= (sum |c_i(t)|^2)^{1/2} <= (max_i |c_i(t)| *
   sum_i |c_i(t)|)^{1/2}. The first inequality uses only that the signs are orthonormal, so complex c_i are allowed.
   Cauchy-Schwarz in L_2(mu) and int sum |l_i x_i| dmu = |l|_1 finish the proof. The expectation is a finite average,
   so it can be exchanged with the integral without any assumption on mu.
2. **Lemma B (fractional assignment). OK.** The set where i is the least index attaining max_j w_j a_j(t) is
   measurable. The closure C of V - [0,infinity)^n is closed, convex and stable under subtracting nonnegative vectors.
   Hence a separating functional w is nonnegative and nonzero, and the least-index choice contradicts the separation.
   The loss eta > 0 comes from taking a closure; the later choice eta = gamma^2/2 is allowed.
3. **Lemma C (colouring). OK.** The perturbed matrix has zero diagonal, positive off-diagonal entries and row sums 1.
   It is irreducible, also for n = 2, so it has a positive left eigenvector u for the eigenvalue 1. Comparing a
   minimal colouring with the t recolourings of one vertex i gives t * (weight between i and its class) <= 2u_i.
   Dropping the incoming weight gives own-class out-weight at most 2/t. The limit eps -> 0 is legitimate because there
   are finitely many colourings. The remark about t^2 colours without Perron-Frobenius is also correct.
4. **Weights in Section 5. OK.** Lemma A is the hypothesis of Lemma B with alpha = gamma^2. So d_i = int rho_i |x_i|
   dmu >= gamma^2/2, and w_ij = int rho_j |x_i| dmu satisfies sum_{j != i} w_ij <= 1 - d_i <= 1.
5. **Key estimate. OK.** It uses only sum_{j in A} rho_j <= 1 and the triangle inequality, and gives
   ||sum_A l_i x_i|| >= sum_A |l_i| (d_i - W_A(i)), where W_A(i) = sum_{j in A, j != i} w_ij.
6. **Constants. OK.** With t = ceil(8/gamma^2), W_A(i) <= 2/t <= gamma^2/4. So each class is
   (gamma^2/2 - gamma^2/4)-good.
7. **Uniformity. OK.** No constant depends on n, on mu or on the scalar field.
8. **Range of the statement (remark).** Since singletons are 1-good, the theorem has content only for
   n > ceil(8/gamma^2) >= 8. Tests with few vectors do not test it (Section 4).

### Corollary 2

9. **Constants. OK.** The vectors y_i = Tx_i/||Tx_i|| satisfy RS with constant gamma/d, because 1 <= ||Tx_i|| <= d.
   Theorem 1 gives ceil(8d^2/gamma^2) classes that are gamma^2/(4d^2)-good for (y_i). Going back to (x_i) costs one
   more factor d.
10. **Zonoids. OK.** The support function of K is l -> ||sum l_i x_i||. It has the form int |sum l_i z_i| dmu exactly
    when K is a zonoid. This standard fact is used only to rephrase the hypothesis.

### Proposition 3

11. **RS constant of the edge system of K_{d+1}. OK.** I recomputed E|S|^4 = 2|a|_2^4 + |sum a_i^2|^2 - 2 sum |a_i|^4
    <= 3|a|_2^4 for complex a. With Hoelder's inequality this gives E|S| >= |a|_2/sqrt(3).
12. **Number of classes. OK.** A class that contains a cycle has a vanishing sum with coefficients +1 and -1. So every
    class is a forest with at most d edges, and d(d+1)/2 edges need at least (d+1)/2 classes.
13. **From d to gamma. OK.** For gamma <= 1/sqrt(3), d = floor(1/(3 gamma^2)) works.
14. **Simpler example (remark).** For n copies of one unit vector the RS constant is E|eps_1+...+eps_n|/n >=
    1/sqrt(2n) (Khinchin's inequality with the best constant), and every good set is a singleton. So M(gamma) >=
    floor(1/(2 gamma^2)) for gamma <= 1/sqrt(2). This is the "identical vectors" example that is standard for Elton's
    theorem (5.3). It is stronger than 1/(6 gamma^2), and CONSTRUCTOR uses the same example in Proposition 9(c).

### Proposition 4

15. **Inequality. OK.** The pointwise claim E|sum eps_i c_i| <= max(p,q) follows from the convexity of x -> E|x + Y|.
    Since |sum c_i| = |p - q| = 2max(p,q) - (p+q), integration gives the constant 2gamma - 1.
16. **Sharpness. OK.** In the cycle system the RS constant is 1/2 and sum x_i = 0.
17. **Complex scalars (remark).** The restriction to real scalars is unnecessary. From |z| = (1/4) int_0^{2pi}
    |Re(e^{is}z)| ds, the pointwise inequality 2E|sum eps_i c_i| <= |sum c_i| + sum |c_i| holds for complex c_i too.

### Remark 5

18. **OK.** Hoeffding's inequality gives P(S) >= 1 - 2exp(-t^2/2). The evaluation at eta = sigma*eps gives RS. The
    norm of sum f_i is at most t sqrt(n). The word "bad" is never defined; it should say "not beta-good for any beta >
    t/sqrt(n)".

### Proposition 6

19. **Transfer. OK.** The normalisation gamma' <= ||Jx_i|| <= 1 costs one factor gamma', which explains gamma'^3/4.
20. **Projective-plane example. OK.** The union bound over n lines gives |S| >= (3/4)2^n. In the identity for e_p the
    lines through p have total coefficient 1/(q+1) and the others -1/(q(q+1)), all at most 2/q in absolute value.
    Lemma A is correctly used for vectors of norm at most 1.
21. **What it excludes (remark).** The upper bound for gamma'^2 is below 1 only from q = 97 on (n = 9,507), so the
    example is asymptotic. It excludes a single minorant for the whole system. It does not exclude "split first, then
    map": a beta-good set A always has the minorant x_i -> beta e_i into l_1^A.

### Remarks 7 and 8

22. **Remark 7. OK.** Taking l = (1,...,1) gives gamma n <= T n^{1/p}.
23. **Remark 8. OK.** The diagonal argument is correct, because every finite subset of a limit class lies in one class
    of a finite stage. In the l_1-sum the norm is the sum of the block norms, so RS_gamma passes to the sum with the
    same gamma.

### Proposition 9

24. **Pajor's lemma. OK.** The induction is the standard one, and the empty set is counted correctly.
25. **Part (a). OK.** Two families of more than 2^{n-1} subsets of [n] intersect. The value 1/2 for complex scalars is
    correct.
26. **Part (b). OK.** It is Proposition 12 with beta = 1. A sign pattern is an extreme point of the cube, so it is
    attained with margin 1 only if it belongs to P_A S.
27. **Part (c). OK.** Here |S u -S| = 2, delta = 2^{1-n}, and n sets are needed.
28. **Common gates. OK.** gamma <= E g <= gamma/2 + P(g >= gamma/2) gives density at least gamma/2.

### Cutting lemma, corner lemma, Propositions 12 and 11

29. **Cutting lemma. OK.** Two consecutive blocks always lose a factor theta, including at the last block, so there
    are at most 2 floor(log_{1/theta}(1/delta)) + 1 blocks.
30. **Corner lemma. OK.** The induction uses the segment between two corner points and the slice y_a = c, which is
    convex.
31. **Proposition 12. OK.** The density of attained patterns is submultiplicative and monotone. A block of density
    above 1/2 splits into two good sets by the argument of 9(a). The hypothesis max |y_i| >= beta is used for
    singletons.
32. **Proposition 11. OK.** The reflection u -> sigma - u preserves the box of sign sigma, which gives
    q >= 2d(B) - 1 > 1/2.

### Proposition 13

33. **Minimax. OK.** The maps T form a compact convex set and the form is bilinear, so RS_gamma is equivalent to the
    existence of T with E[eps_i T_i] >= gamma for all i.
34. **Main inequality. OK.** Making T odd preserves E[eps_i T_i] and does not increase the l_ij. The coupling between
    eps~ and eps^ changes only coordinates in A other than i. The point y = E_{nu_sigma} T does not depend on i, as
    the corner lemma requires.
35. **Examples. OK.** L <= 2 for linear and L <= 4 for quadratic selections. The trapezoid face is not centrally
    symmetric, so that body is not a zonotope.

### Remarks 10 and 14

36. **Remark 10. OK, given Rider's theorem.** The multiplicity bound, the product-group argument that makes the
    constant uniform and the real case are correct. The quotation from Bourgain-Lewko is accurate. Pisier,
    arXiv:1602.02430, Section 2, attributes the same theorem to Rider for characters. I did not have access to Rider's
    paper.
37. **Remark 14. OK.** The norm on X x X is complex-homogeneous and extends the norm of X. The pair (x, ix) shows what
    is claimed.

### CONSTRUCTOR's Section 7

38. **First bullet. Wording to be fixed** (issue 3 above). "Embeds isomorphically into L_1" needs "with distortion at
    most d", and M and beta then depend on d.
39. **Reformulation from Proposition 12. OK.**
40. **Slab templates. OK.** Hoeffding's inequality and the bound on |C| give density above 1/2, and Proposition 9
    applies.
41. **"Every Banach space embeds into l_infinity". Wording.** This is true for separable spaces, and only the
    finite-dimensional span matters here.
42. **Cube version. OK up to a constant.** The functions f_i need not have norm 1. Normalising them costs a factor
    gamma in beta.

### CONSTRUCTOR's Section 8

43. **Cluster bound. OK.** John's theorem and E|sum eps_i e_i| <= (sum |e_i|^2)^{1/2} give N <=
    d(1+delta)^2/(gamma-delta)^2.
44. **Midpoint example. OK.** The norm formula, RS_{1/3} and the factor 3 are correct.
45. **Everything else** in that section is heuristic and says so. I did not treat it as a claim.

No step is marked GAP or ERROR.

## 4. Computations rerun

**4.1 Rerun.** Both scripts run without error and reproduce the recorded outputs byte for byte (6.4 s and 0.1 s).

**4.2 What the constructor's scripts test.**
- `sanity_check_L1.py` uses n = 12 vectors and 8 to 11 colours, so at least half of the classes are single vectors in
  every trial. The recorded own-class load of the Perron colouring is 0.0000 in five of six trials. The script never
  computes gamma. It therefore does not test Theorem 1 where the theorem has content.
- `sanity_check_chain.py` is an exact check of Proposition 9(b) for n = 10 and does what it says.

**4.3 Independent code.** I wrote it without using the constructor's scripts: `audit/indep_L1.py`,
`audit/indep_props.py`, `audit/indep_remarks.py`. Verification is in exact rational arithmetic unless the table says
LP or numerical.

| Statement | Test | Result |
|---|---|---|
| Lemmas A and B | 2,880 random integer systems in l_1^m, exact certificates | no violation |
| Key estimate of Section 5 | 14,400 instances | no violation |
| Lemma C | 1,280 random stochastic matrices | load <= 2/t always, largest ratio 0.887 |
| Theorem 1 with many more vectors than classes | 4 systems, n = 321 to 1,001, 32 classes | holds with a large margin (4.4) |
| Proposition 3 | RS constant for all d < 400 | as claimed |
| Proposition 4 | 4,000 integer vectors; complex version numerically | no violation |
| Proposition 6 | identity for e_p, q = 2, 3, 5, 7, 11 | correct |
| Proposition 9(a), (b) | all symmetric sign sets for n = 2,...,5 (65,535 sets for n = 5) | no violation |
| Proposition 11 | 753 random polytopes in dimensions 3 and 4 (LP) | no violation |
| Proposition 12 | 1,267 instances (LP) | no violation |
| Proposition 13, main inequality | 738,762 instances | no violation, equality occurs |
| Midpoint example of Section 8 | D = 1, 2, 3 (numerical minimisation) | smallest value 0.456, claimed at least 1/3 |

Small explicit systems, computed exactly. Here alpha is the best constant in Lemma A, so the lemma says
alpha >= gamma^2. The last two columns are the least number of (gamma^2/4)-good classes and the bound of Theorem 1.

| System | n | gamma | alpha | least number | ceil(8/gamma^2) |
|---|---|---|---|---|---|
| edges of K_3 | 3 | 1/2 | 1/2 | 2 | 32 |
| edges of K_4 | 6 | 1/2 | 1/3 | 2 | 32 |
| cycle C_5 | 5 | 1/2 | 1/2 | 2 | 32 |
| four copies of one vector | 4 | 3/8 | 1/4 | 4 | 57 |
| (e_0 + e_i)/2, i = 1,...,5 | 5 | 11/16 | 3/5 | 1 | 17 |
| lines of the Fano plane | 7 | 1/2 | 1/3 | 1 | 32 |

**4.4 An example that can be checked by hand and has content.** Let the coordinates be the pairs {i,j} with i < j <=
n, and let x_i be 1/(n-1) times the sum of e_{ij} over j > i minus the sum of e_{ij} over j < i, in l_1. Then:
- ||x_i|| = 1.
- For real l, E||sum l_i eps_i x_i|| = (1/(n-1)) sum_{i<j} max(|l_i|,|l_j|) >= |l|_1/2, with equality for
  l = (1,...,1). For complex l the first "=" becomes ">=". So the RS constant is exactly 1/2.
- sum x_i = 0, so [n] is not good for any beta. A partition is really needed.
- With rho_i = 1/2 on every pair that contains i, one gets d_i = 1/2 and w_ij = 1/(2(n-1)).
- Theorem 1 promises 32 classes that are 1/16-good.
- For n = 321 my colouring has classes of size 10 or 11. The key estimate certifies them as 0.484-good, and their true
  constants (n-|A|)/(n-1) are at least 0.968.

Three more systems of this kind with unequal weights (n = 401, 401, 1,001) behave in the same way.

## 5. Literature check

I read every source below at the place cited, unless I say otherwise.

### 5.1 Theorem 1 is a short combination of known results

| Step in CONSTRUCTOR | Where it was known |
|---|---|
| Lemma A | L. E. Dor, *On embeddings of L_p-spaces in L_p-spaces*, PhD thesis, Ohio State University, 1975, Appendix A, Proposition A, case p = 1 |
| Lemma B | Same thesis, Proposition 2.4. Dor says it was proved for L_1 and finite sequences in *On projections in L_1*, Ann. of Math. 102 (1975), 463-474 |
| Lemma C | Bourgain; short proof with the constant 2/t by K. Ball. See W. B. Johnson and G. Schechtman, *Finite dimensional subspaces of L_p*, Handbook of the Geometry of Banach Spaces, vol. 1, passage on restricted invertibility on l_p^n |
| Key estimate | H. P. Rosenthal, *On relatively disjoint families of measures*, Studia Math. 37 (1970), 13-36, Section 3, condition (8) and Proposition 3.1 |

- Dor's Proposition A has the same proof as Lemma A. It assumes a lower l_1-bound for all scalars. The proof averages
  over signs in its first line and uses only the averaged bound, so RS_gamma is enough.
- Dor's Proposition 2.4 has no loss eta, because the set of admissible (rho_i) is weak* compact.
- Both facts are Parts I and II of an exercise in a textbook: D. Li and H. Queffelec, *Introduction to Banach Spaces:
  Analysis and Probability*, vol. 1, Cambridge, Chapter 7, Exercise VII.12 ("Dor's Theorem").
- Rosenthal works with disjoint sets E_j instead of weights rho_j. The computation is the same.
- Lemma C is stated as a partition theorem for matrices, with the constant 2/k and Ball's proof, in slides of A.
  Giannopoulos, *Interlacing polynomials, restricted invertibility and multi-paving*, Part I, Summer School in
  Operator Theory, Athens, July 2019 (users.uoa.gr/~akatavol/8school/summer-school-2019-1.pdf). An infinite version is
  Theorem 18 of P. Koszmider and A. Martinez-Celis, arXiv:1911.01336, attributed there to Bourgain and to
  Bourgain-Tzafriri.

The combination is short. Take rho_j from Dor's Proposition 2.4, so that int rho_j |x_j| dmu >= gamma^2 and sum rho_j
<= 1. Let psi_j = rho_j times the conjugate of sgn x_j, and b_ji = int psi_j x_i dmu. The matrix (b_ji) has norm at
most 1 on l_1^n and diagonal at least gamma^2. Split [n] into k = ceil(4/gamma^2) sets on which the off-diagonal part
has norm at most 2/k. If l is supported on such a set A, then
||sum_A l_i x_i||_1 >= sum_{j in A} |sum_{i in A} b_ji l_i| >= (gamma^2 - 2/k)|l|_1 >= (gamma^2/2)|l|_1.
This is Theorem 1 with 4/gamma^2 and gamma^2/2 in place of 8/gamma^2 and gamma^2/4.

### 5.2 Closest statements in print

- **One subset of proportional size.** Li-Queffelec, Chapter 7, Exercise VII.13: if g_1,...,g_n >= 0 have norm 1 in
  L_1 and int max g_j >= cn, then some D with |D| >= c^2 n/128 satisfies int |sum_D a_j g_j| >= (c/4) sum_D |a_j|. By
  Lemma A this applies to g_j = |x_j| with c = gamma^2, and the last step of the proof works for x_j as well. The book
  attributes the result to Bourgain (1982), which I could not open.
- **A partition for translates.** E. Odell, B. Sari, Th. Schlumprecht and B. Zheng, Trans. Amer. Math. Soc. 363
  (2011), 6505-6529, Remark 2.8(c) (read in arXiv:0906.1162), credited to D. Freeman: a sequence of uniformly discrete
  translates of a nonzero f in L_1(R) "can be split into a finite number of subsequences, each equivalent to the unit
  vector basis of l_1". Such translates satisfy RS_gamma for some gamma > 0: take disjoint translates of an interval
  on which f has positive mass. So this is an instance of Theorem 1, in infinite form.
- **One good infinite subsequence in any Banach space.** J. Bourgain, Israel J. Math. 32 (1979), 289-298, as quoted
  and proved in J. Lopez-Abad and P. Tradacete, arXiv:1408.0478, Proposition 6.2: every bounded infinite sequence with
  the hypothesis of 10.5 has a subsequence equivalent to the l_1 basis. This is close to Remark 8 and should be cited
  there.

I did not find Theorem 1 itself, that is, the partition statement for all RS_gamma systems in L_1.

### 5.3 Other statements

- **Proposition 3.** S. Mendelson and R. Vershynin, arXiv:math/0201048, introduction, on Elton's theorem: the upper
  bound delta^2 for the proportion "follows from the example of identical vectors". The same example gives the order
  gamma^{-2} here.
- **Propositions 9, 11, 12.** Their tool is Pajor's lemma. I did not find these partition statements in the sources
  searched. M. Lewko's question MathOverflow 220321 asks for a partition into shattered sets when every projection
  satisfies |P_A S| > 2^{c|A|}. Proposition 9(b) assumes the much stronger |S u -S| >= delta 2^n, so it does not
  answer that question. It also does not conflict with the negative answer claimed in the deep status, Section 6.6.
- **Citations in CONSTRUCTOR.** I checked those to arXiv:1701.03780 (Lemmas 3 and 9), arXiv:1608.03040 (Theorem 1),
  Bourgain-Lewko (introduction) and arXiv:1602.02430 (Section 2). They are accurate.

### 5.4 Is Problem 10.5 still open?

I found no solution and no partial result.
- OpenAlex lists 14 works citing Bourgain-Lewko. None is about 10.5, judging by the titles and by the deep status,
  whose author checked titles and abstracts.
- G. Pisier, arXiv:1704.02969, repeats Problem 10.4 only.
- M. Lewko, arXiv:2606.06669, and his repository `sidon-decomposition` (December 2026) treat characters, not Banach
  spaces. The repository was developed with AI, and its README says "No independent human verification is claimed."
- S. Li, Hexagon 2612.04616 (20 December 2026; "Primarily AI-generated", unrefereed), answers a question of Naor on
  Elton's theorem negatively with n unit vectors in l_1. It concerns one good subset, and the average norm of its sums
  is only of order sqrt(n) log n. So it neither contradicts Theorem 1 nor bears on 10.5.
- The local dumps of Palomar, Hexagon and arXiv metadata have no other hit for this problem.

### 5.5 What I could not read

- Dor's Annals paper (I read his thesis, which contains the statements).
- Bourgain's Lecture Notes 889, and Bourgain-Tzafriri in *Analysis at Urbana* (for Lemma C I relied on the survey, the
  slides and arXiv:1911.01336).
- Bourgain's Studia Math. paper of 1982 and Israel J. Math. paper of 1979 (quoted from the sources named above).
- Rider's paper of 1975.

## 6. Verdict

**VALID WITH MINOR FIXES.** The verdict for each result is in the table of Section 0. The fixes:

1. **Credit (needed).** Attribute Lemma A and Lemma B to Dor (1975) and the key estimate to Rosenthal (1970). For
   Lemma C add the functional-analytic form (Bourgain; K. Ball). Mention the proportional version (Li-Queffelec,
   Exercise VII.13) and the translates version (arXiv:0906.1162, Remark 2.8(c)).
2. **Novelty line (needed).** Replace it by: "I did not find the statement in print; it is a short combination of
   known results."
3. **Section 7, first bullet (needed).** Write "embeds into L_1 with distortion at most d, with M and beta depending
   on gamma and d".
4. **Section 7 (needed).** Say plainly that the case X = C(K) is equivalent to the full problem. The text says only
   that the question "is really about C(K)-norms".
5. **Proposition 3.** Mention that n copies of one vector already give the order gamma^{-2}.
6. **Proposition 6.** Say that the example is asymptotic (q >= 97) and excludes one minorant for the whole system.
7. **Remark 5.** Define "bad".
8. **Remark 8.** Cite Bourgain (1979) through arXiv:1408.0478, Proposition 6.2.
9. **Section 7, cube version.** Say that normalising the f_i changes beta by a factor gamma.
10. **Sanity script for Theorem 1.** Add a test with more vectors than classes, for example the system of 4.4.
11. **Proposition 4 (optional).** Drop the restriction to real scalars.

No fix touches a proof. The three most serious issues, the opinion on Theorem 1 + Corollary 2 and the suggested
wording for the record are in Section 0.

## Appendix. Two side remarks of the auditor

These are my own, unreviewed, and not part of the claim or of the verdict. I tested both numerically
(`audit/indep_remarks.py`) and found no violation. Neither should be used without a separate check. I made only a
brief literature search for them.

**S1. The proof of Theorem 1 also works in Banach lattices of finite cotype.** Let X be a Banach lattice with E||sum
eps_i g_i|| <= C||(sum |g_i|^2)^{1/2}|| for all finite families in X. Such a C exists when X is q-concave for some q <
infinity (arXiv:1408.0478, Section 5, which also says that this is equivalent to finite cotype). Let x_1..x_n be unit
vectors in X with RS_gamma and put c = (gamma/C)^2.
- *Lemma A.* gamma|l|_1 <= C||(sum |l_i x_i|^2)^{1/2}|| <= C||max |l_i x_i| ||^{1/2} ||sum |l_i x_i| ||^{1/2}
  <= C||max |l_i x_i| ||^{1/2} |l|_1^{1/2}. Hence ||max |l_i x_i| || >= c|l|_1.
- *Lemma B.* For a positive functional phi, phi(max w_i|x_i|) is the maximum of sum w_i phi_i(|x_i|) over positive
  phi_i with sum phi_i = phi. By minimax there are positive phi_i in X* with ||sum phi_i|| <= 1 and phi_i(|x_i|) >= c.
  For Koethe function spaces this is Dor's Proposition 2.4.
- *Rest of the proof.* With w_ij = phi_j(|x_i|), Lemma C for t = ceil(4/c) and the key estimate give classes that are
  (c/2)-good.

So 10.5 would hold for all such lattices and their subspaces, with M = ceil(4C^2/gamma^2) and beta = gamma^2/(2C^2).
Example outside Corollary 2: in the l_1-sum of l_1^n and l_4^n take (e_i/2, e_i/2) and (e_i/2, -e_i/2) for i <= n.
These are 2n unit vectors with RS_{1/4}, and C = 3^{1/4} works for every n. Their span contains l_4^n isometrically.
Since L_1 has cotype 2, the spans do not embed into L_1 with distortion bounded in n.

**S2. A partition result for tensor squares (possibly of use for P372).** Let x_1..x_n be vectors of norm at most
1 in a real Banach space X with RS_gamma. Then [n] splits into at most ceil(8/gamma^2) sets A with
||sum_A l_i x_i (x) x_i|| >= (gamma^3/4) sum_A |l_i| in the injective tensor square of X. For X = C(K) the norm is the
supremum over K x K of |sum_A l_i x_i(s) x_i(t)|. So every bounded Rademacher-Sidon system would be a finite union of
systems whose two-fold tensor is Sidon.

*Proof.* By minimax (step 33) and oddness there are f_eps in B_{X*} such that T_i(eps) = f_eps(x_i) is odd and E[eps_i
T_i] >= gamma. Let That_i(S) be the Walsh coefficients of T_i. Only odd |S| occur, and sum_S That_i(S)^2 <= 1. Apply
Lemma C to w_ij = That_i({j})^2 with t = ceil(8/gamma^2). In a class A this gives sum_{j in A, j != i} That_i({j})^2
<= gamma^2/4. Fix sigma in {-1,1}^A and rho = gamma/2. Let eta be a random sign vector, independent of eps, with
independent coordinates of mean rho sigma_i for i in A and mean 0 otherwise. The functional Phi = E[f_eps (x) f_{eps
eta}] has norm at most 1, and Phi(x_i (x) x_i) is the sum over S contained in A of That_i(S)^2 rho^{|S|} prod_{j in S}
sigma_j. The term S = {i}, the other singletons and the sets with |S| >= 3 give sigma_i Phi(x_i (x) x_i) >=
rho(gamma^2 - gamma^2/4 - rho^2) = gamma^3/4 for every i in A. Taking sigma = sgn(l) finishes the proof. QED

For complex scalars the same argument with x_i (x) conj(x_i) gives the constant gamma^3/8. For characters
||sum l_i x_i (x) conj(x_i)|| = ||sum l_i x_i||, so this would give a partition as in Remark 10 without Rider's
theorem, with M = ceil(8/gamma^2) and beta = gamma^3/8.
