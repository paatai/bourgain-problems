# strong-elton (P371 = Bourgain-Lewko Problem 10.5): hostile audit of CONSTRUCTOR2.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file:** `targets/strong-elton/CONSTRUCTOR2.md` (646 lines, 54,010 bytes).
- **SHA-256:** `ea8a326b600c7d687fc510e10c6b2e79dd3e44f9277a96a390aba70586d0fcdb`, the same at the start of the audit
  and after this report was written.
- **Script audited:** `scripts2/verify_tree.py` (SHA-256 `37964af3...`) with `scripts2/verify_tree.out` (`85aa48f9...`).
  Both hashes are the ones printed in the audited file (l. 531-533).
- **Question:** `problems/p371-e2-strongelton-partition-problem-bl-problem/problem.tex`, compared with the published
  paper and with the arXiv TeX.
- **My files:** scripts, outputs and one Lean file in `audit2/`, downloads in `audit2/refs/`. The `.out` files are
  ignored by git, so the numbers that matter are repeated here. I ran no git command in this repository and posted
  nothing. I opened no file named BLIND*.md.

Notation, as in the claim. |l|_1 = sum |l_i|, and r_i, eps_i are independent uniform signs. RS_gamma is the hypothesis
gamma |l|_1 <= E||sum l_i r_i x_i|| for all scalars l. A set A is beta-good if ||sum_A l_i x_i|| >= beta sum_A |l_i| for
all scalars l. [BL] is Bourgain-Lewko 2017, [E] is L. Eriksson's working paper on Problem 10.4 (Section 5).

## 0. Result

**Theorems 1 and 1C are VALID: the answer to Problem 10.5 is negative for every gamma < 1, for real and for complex
scalars.** I checked every step of every proof in the file twice, line by line, and found no mathematical error. The
main theorem, its complex version and the transfer in Corollary 2 are also checked in Lean (Section 4.3). What needs
fixing is credit, two wrong statements about one source, and some wording. No proof has to change, so the verdict for
the file as a whole is **VALID WITH MINOR FIXES** (F1-F6 in Section 7).

| Statement | Verdict |
|---|---|
| Theorem 1 (real scalars, every gamma < 1) | VALID |
| Theorem 1C (complex scalars, every gamma < 1) | VALID |
| Remark 1.1 (gamma = 1) | VALID |
| Corollary 2, general statement and part (ii) (c_0, l_infinity, C(K)) | VALID |
| Corollary 2(i) (real spaces without finite cotype) | VALID WITH MINOR FIXES (F2, F3) |
| Corollary 3 (infinite form) | VALID |
| Proposition 4(a) and 4(b) (number of classes) | VALID |
| Theorem 5 (Koethe function spaces with an upper square-function estimate) | VALID |
| Corollary 6(a) (finite cotype: positive answer) | VALID, given the quoted theorem on q-concavity |
| Corollary 6(b) (no finite cotype: negative answer) | VALID WITH MINOR FIXES (F2, F3) |
| Remarks in Sections 2.2, 5, 7 and 9 | correct as stated (but see F4) |
| Credit and sources (Section 2 of the claim) | needs fixes F1-F5 |

**The three most serious issues**

1. **Credit.** The negative answer is in substance Eriksson's. The construction is his, he announces a manuscript on
   10.5, and the systems in [E] already refute 10.5 for every gamma < 1, by the same one-point argument that the claim
   uses (two lines, see 5.3). The claim credits him correctly, but its Remark 2.3 says that the route through [E] gives
   only one small gamma. It also never mentions G. Pisier, who suggested exactly this type of construction in print in
   2019. The sheet must name both.
2. **Two false statements about a source.** The paper cited as "[HV] T. Hytonen, M. Veraar" is by S. Kwapien, M. Veraar
   and L. Weis. Its Theorem 2.3 (Maurey-Pisier) is not "stated and proved there for real spaces": it is quoted there
   without proof, and no scalar field is named. Corollaries 2(i) and 6(b) rest on this theorem. It is classical and is
   used in its standard form, so this is a citation error and not a gap. I could not open the original 1976 paper.
3. **Scope of the positive half.** Theorem 5 and Corollary 6 concern Koethe function spaces only. For general Banach
   spaces of finite cotype (for example the trace class) the question with constants depending on the space stays open.
   The file says so; a summary must not drop it. In the other direction, the restrictions for complex spaces (real
   spaces only in 2(i), gamma < 2/pi in 6(b)) are not needed (Appendix).

## 1. Claim as stated

Quoted from CONSTRUCTOR2.md, l. 145-157.

> **Theorem 1 (negative answer, real scalars).** For every gamma in (0,1), every integer M >= 1 and every beta > 0
> there are a finite set Omega and functions x_1, ..., x_n: Omega -> {-1, 0, 1} with max_Omega |x_i| = 1, so unit
> vectors of the real space l_infinity^N with N = |Omega|, such that
>   (a) E||sum_i l_i r_i x_i||_inf >= gamma |l|_1 for all real l, and
>   (b) for every partition [n] = A_1 u ... u A_M there are j and a set L contained in A_j with
>       ||sum_{i in L} x_i||_inf < beta |L|; in particular A_j is not beta-good.

> **Theorem 1C (complex scalars).** The same holds for complex scalars: for every gamma in (0,1), M >= 1 and beta > 0
> there are unit vectors x_1, ..., x_n of the complex space l_infinity^N (with values in {0} u {K-th roots of unity},
> K even) such that E||sum l_i r_i x_i||_inf >= gamma |l|_1 for all complex l and (b) holds.

The other statements, in short:

- **Corollary 2.** If X contains l_infinity^m's lambda-uniformly, 10.5 fails inside X for every gamma < 1/lambda. So it
  fails for every gamma < 1 in (i) every real Banach space without finite cotype and (ii) c_0, l_infinity and C(K), K
  infinite, real or complex.
- **Corollary 3.** For every gamma < 1 one infinite sequence of unit vectors satisfies RS_gamma, and in every finite
  partition some class is not equivalent to the l_1 basis.
- **Proposition 4.** The number of classes needed for n vectors is (a) at most C log(n+1) + C for some beta_0(gamma),
  and (b) at least c sqrt(log n / log log n) for every beta > 0.
- **Theorem 5, Corollary 6.** In a Koethe function space with E||sum eps_i y_i|| <= D ||(sum |y_i|^2)^{1/2}||, 10.5
  holds with ceil(8D^2/gamma^2) classes and beta = gamma^2/(4D^2). So in a Koethe function space X, 10.5 (with
  constants depending on gamma and X) holds if and only if X has finite cotype.

## 2. Does it answer the sheet's question

### 2.1 Side by side

The sheet quotes Problem 10.5 as follows. The quotation agrees with the arXiv TeX (l. 620-624) and with the published
version (Ann. Inst. Fourier 67 (2017), pp. 1348-1349).

> "Let $x_1,x_2,\ldots,x_n$ be a set of unit vectors in a Banach space $X$. Assume that
> $$ \gamma \sum_{i=1}^{n}|\lambda_i| \leq \int \left|\left| \sum_{i=1}^{n} \lambda_i r_i(\omega) x_i \right|\right|d\omega $$
> for all scalar sequences $\{\lambda_i\}$ and $\gamma>0$. Does there exists a $M:=M(\gamma)$ and
> $\beta:=\beta(\gamma)>0$ such that $\{1,2,\ldots,n\}$ may be partitioned into $M$ sets $\{A_j\}_{j=1}^M$ such that
> $$\beta \sum_{i \in A_j}|\lambda_i| \leq  \left|\left| \sum_{i\in A_j} \lambda_i x_i \right|\right|?$$"

| | Problem 10.5 | Theorems 1 and 1C |
|---|---|---|
| Space | every Banach space X | X = l_infinity^N, real (Theorem 1) or complex (Theorem 1C) |
| Vectors | n unit vectors, n arbitrary | n unit vectors, n depends on gamma, M and beta |
| Hypothesis | gamma sum abs(l_i) <= Rademacher average, all scalars l | the same, for the given gamma |
| Asked | M(gamma), beta(gamma) > 0 and a partition into M sets, all beta-good | for every M and beta > 0 no such partition exists |
| Scalars | not specified | both cases |

### 2.2 The points where the reading could go wrong

1. **What M and beta may depend on.** The problem writes M := M(gamma) and beta := beta(gamma). So the answer is
   negative for a given gamma if for every M and every beta > 0 some system satisfies RS_gamma and has no good
   partition. Theorem 1 states this. If M and beta may also depend on X, the answer is still negative, because
   everything happens inside the single space c_0 (Corollary 2(ii)). If they may depend on n, the question is trivial
   (M = n, beta = 1).
2. **Normalization of the average.** [BL] use "independent Rademacher functions" (p. 1322, after (1.2)) and the plain
   integral over their probability space. For n vectors this is the average over the 2^n sign patterns, as in the claim.
3. **All gamma or only small gamma.** RS_gamma' implies RS_gamma when gamma < gamma', so the case of gamma near 1 is the
   hard one, and it is covered: the system has constant at least 1 - D/B^2 >= 1 - 1/s, and s is free. The answer is
   negative for each gamma in (0,1). For gamma = 1 it is trivially positive, and for gamma > 1 no unit vectors satisfy
   the hypothesis.
4. **Scalars.** The problem does not name the field; elsewhere [BL] use complex coefficients (p. 1321, (1.1)). A
   partition is excluded by the coefficients 1_L, so (b) does not depend on the field. Only (a) does, and it is proved
   for real l in Theorem 1 and for complex l in Theorem 1C.
5. **Empty classes and "at most M" classes.** Both are covered: the proof uses only a map from the indices to [M].

**Conclusion.** The theorem answers the question on the sheet, exactly as asked. It is not a weaker or a different
statement.

### 2.3 What is settled and what is not

- Settled: Problem 10.5 as printed. Also settled, if M and beta may depend on X: real spaces without finite cotype and
  C(K) for infinite K (negative), Koethe function spaces of finite cotype and their subspaces (positive).
- Not settled: constants depending on X for general spaces X of finite cotype; the true growth of the number of classes,
  between sqrt(log n / log log n) and log n. The claim lists both as open (Section 9).
- The implication on the sheet goes from 10.5 to 10.4, so a negative answer to 10.5 says nothing about 10.4 (P370).

## 3. Step-by-step check

"OK" means that I verified the step myself, independently of the computations. Line numbers refer to CONSTRUCTOR2.md.

### 3.1 Theorem 1 (Sections 4 and 5)

1. **The tree (l. 213-227). OK.** Vertices are the words of length at most D = Mh over [M]. The state S(w) in Z^M and
   the gate G_w = 1 if |S(w)|_2 < B depend only on the signs at the strict prefixes of w. The words of length D + 1
   carry a state but no vector. n = sum_{d<=D} M^d and N = 2^n are finite.
2. **Lemma 4.1, |S_i(w)| <= B. OK.** An open gate gives |S_i(w)| < B, hence <= B - 1 because S_i(w) and B are integers.
   One coordinate then moves by at most 1. A closed gate changes nothing.
3. **Lemma 4.2, unit norm. OK.** The signs chosen keep all coordinates in {0,1}, so |S|^2 <= M < B^2 along the way. The
   lemma is not even needed: step 4 gives P(G_w = 1) >= 1 - 1/s > 0, so x_w takes a value of modulus 1.
4. **Lemma 4.3, energy bound. OK.** The cross term is E[conj(S_j(w)) G_w eps_w]. The first two factors depend only on
   earlier signs, and eps_w is independent of them with mean 0. So E|S(w)|^2 = sum_{v<w} P(G_v = 1) <= |w|, and Markov
   gives P(G_w = 0) <= D/B^2. The proof uses only that the coordinates are independent, unimodular and centred. This
   matters in step 10.
5. **Lemma 4.4, the path that follows a colouring. OK.** I tried four ways to break it.
   (i) The path w_{t+1} = w_t chi(w_t) and the set L are defined from chi alone and do not depend on the point omega.
   (ii) Count: the colours of w_0, ..., w_D are read, that is Mh + 1 readings, so some colour occurs h + 1 times.
   (iii) The last state used is S(w_{T+1}) with T <= D, so it exists and obeys step 2.
   (iv) The words in L have different lengths, so |L| = h + 1.
   Then sum_{w in L} X_w = S_i(w_{T+1}) at every point, so its sup norm is at most B.
6. **Proposition 5.1, real case (l. 287-295). OK. This is the decisive step.** For given l and r take the point omega(r)
   with eps_w = sgn(l_w) r_w. There l_w r_w x_w = |l_w| G_w. The sup norm is at least the value at this point, and
   r -> omega(r) is a bijection of {-1,1}^V, so averaging over r gives sum |l_w| P(G_w = 1). Nothing is assumed about
   the signs, the size or any symmetry of l. The point may depend on r because the sup is taken for each r.
7. **Parameters (l. 305-311). OK.** s >= 2; B^2 >= sD, so 1 - D/B^2 >= 1 - 1/s >= gamma; B^2 >= 2sM > M; and
   B < sqrt(sMh) + 1 <= beta h/2 + beta h/2.
8. **No good partition (l. 312-314). OK.** Some class contains L with ||sum_L x_w|| <= B < beta |L|, so l = 1_L violates
   the lower estimate on that class.
9. **Quantifiers. OK.** gamma is fixed first, M and beta are arbitrary, the system comes last.

### 3.2 Theorem 1C and Remark 1.1

10. **Proposition 5.1, complex case (l. 297-303). OK.** Here omega(r) = (r_w c_w) with fixed phases c_w in the K-th
    roots of unity. Its law is uniform on the product of the pairs {c_w, -c_w}, not on the whole group, and Lemma 4.3
    is stated for exactly such laws. K even is needed so that -c_w is in the group. The phase error costs cos(pi/K).
11. **Parameters (l. 316-321). OK.** cos(pi/K) and 1 - 1/s are both at least sqrt(gamma), and B + 1 < sqrt(sMh) + 2 <=
    beta h because h >= 4/beta. The pointwise bound is |S_i| < B + 1, since integrality is lost.
12. **Remark 1.1 (gamma = 1). OK.** Every term of the average is at most |l|_1, so equality holds in every term.

### 3.3 Corollaries 2 and 3

13. **Transfer (l. 342-351). OK.** With y_w = Jx_w/||Jx_w|| and ||Jx_w|| in [1/lambda, 1], RS holds with gamma'/lambda,
    and the coefficients ||Jx_w|| on L give the bad set. Also checked in Lean.
14. **Part (i). Proof OK, ERROR in the citation.** What is used is: a real space without finite cotype contains
    l_infinity^n's lambda-uniformly for every lambda > 1. Theorem 2.3 of arXiv:1404.7328 says this ("for some (for all)
    lambda > 1"). The authors given for that paper are wrong (F2), and the theorem is not proved there (F3).
15. **Part (ii). OK.** Disjoint Urysohn functions give isometric copies of l_infinity^m in C(K) for both scalar fields.
16. **Complex spaces (l. 170-173). OK.** The file claims nothing in this case. The missing step is elementary
    (Appendix).
17. **Corollary 3 (l. 357-365). OK.** The norm of the l_1-sum adds over blocks, so RS_gamma holds. For a partition into
    M classes the blocks (M, m), m = 1, 2, ..., give one class with ratios below 1/m for infinitely many m. That class
    is infinite, because these bad sets lie in different blocks.

### 3.4 Proposition 4

18. **Part (a) (l. 367-373). OK.** RS_gamma passes to subfamilies, and [BL, Theorem 1.8] needs only its case l =
    (1,...,1). Each round removes a proportion c(gamma), so the number of rounds is O(log n).
19. **Part (b) (l. 374-385). OK.** log n_M <= 2 C_1 M^2 log M. Padding with an l_1-sum keeps RS_gamma, unit norms and
    the bad sets. The choice M = floor(sqrt(log n/(2 C_1 log log n))) is legitimate for n >= 16, since log log 16 > 1,
    and the case M <= 1 is treated. For beta > 1 no partition exists at all and the quantity has to be read as
    infinite.

### 3.5 Theorem 5 and Corollary 6

20. **Lemma 7.1 (l. 404-419). OK.** q-concave implies r-concave for r >= q; the even-exponent Khintchine bound with
    constant sqrt(2k) also holds for complex coefficients.
21. **Lemma 7.2, positive norming functionals (l. 421-430). OK**, including additivity through u_k = u g_k/(g_1 + g_2).
22. **Lemma 7.3 (l. 432-441). OK.** (sum w_i^2 |x_i|^2)^{1/2} <= (m p)^{1/2} pointwise, and the parameter tau handles
    the norm. The degenerate cases ||m|| = 0 and w = 0 are excluded.
23. **Lemma 7.4, splitting (l. 443-458). OK.** This is a separation argument in R^n. The margin eta replaces
    compactness. The functionals nu_i(g) = phi(1_{E_i} g) are admissible because the sets E_i are disjoint.
24. **Lemma 7.5, colouring (l. 460-471). OK.** The perturbed matrix is stochastic with positive off-diagonal entries.
    The source named (arXiv:1701.03780, Lemmas 3 and 9) contains the statement and attributes it to K. Ball and N.
    Alon.
25. **Proof of Theorem 5 (l. 473-488). OK.** Key estimate ||f|| >= sum_A |l_i| (d_i - W_A(i)); with c = (gamma/D)^2,
    d_i >= c/2 and W_A(i) <= 2/t <= c/4, so each class is (c/4)-good. The factors of d in the isomorphic form are right.
26. **Corollary 6(a) (l. 493-496). OK**, given "finite cotype implies q-concave for some q < infinity" for Banach
    lattices. [LAT, Section 5] states this equivalence; the claim quotes it accurately.
27. **Corollary 6(b) (l. 497-515). Proof OK, same citation errors as in step 14.** The passage to the real part X_r, the
    estimate for J_C, and the average over theta (mean 2/pi) are correct.

### 3.6 Remarks

28. **Remark 2.3 (l. 108-115). OK**, but it understates [E] (F4).
29. **Remarks in Sections 5, 7 and 9. OK.** This includes the cube gate in 9(a), the spans along one path in 9(b), and
    the lower bound for the distortion in 9(c). Item 9(d) is labelled as undecided, rightly.

### 3.7 Cited results

| Source | Place | Result of my check |
|---|---|---|
| [BL] | Problem 10.5, Theorems 1.5 and 1.8, psi_2(C), pp. 1323-1325, 1348-1349 | quoted accurately |
| [E] | Theorem 1, Section 3, checksum, status, AI statement | quoted accurately (Section 5) |
| [LAT] = arXiv:1408.0478 | Section 5; Proposition 6.2 (J. Bourgain) | quoted accurately |
| "[HV]" = arXiv:1404.7328 | Theorem 2.3 | theorem quoted accurately; authors wrong; not proved there (F2, F3) |
| arXiv:1701.03780 | Lemmas 3 and 9 | statement as used |
| [MP] = Maurey-Pisier 1976 | p. 47 | **not checked**: the journal copy is behind an anti-bot page and another server timed out |

## 4. Computations rerun

### 4.1 The script of the claim

I reran `scripts2/verify_tree.py` (4 seconds) and read it. The output is byte-identical to the recorded one, ending in
"ALL CHECKS PASSED", and the script tests what Section 8 of the claim says. It leaves two things of Theorem 1C
untested: the Rademacher bound for complex l, and the energy identity under the law of omega(r) (the script uses the
uniform law on the group). A6 below covers both. The proofs do not use the script.

### 4.2 My own checks

All code was written from the definitions and shares nothing with `scripts2/`. Everything is exact (integers and
fractions), except the cutting planes in A3, the random complex vectors in A6 and the linear programs in A8.

| Script | What was tested | Result |
|---|---|---|
| A1 `a1_exact_small.py` | full enumeration for (M,D,B) = (2,2,2), (2,2,3), (3,1,2), (1,9,3), (1,9,4) | all lemmas hold; (a) holds for 86 to 188 coefficient vectors per tree, most of them non-symmetric; for M = 2 all 128 colourings contain the bad set |
| A2 `a2_lp_constant.py` | the best RS constant over **all** real l, as a linear program with rational certificates, seven trees | never below 1 - D/B^2; for M = 2, D = 2, B = 2 it is exactly 3/4 (bound 1/2), attained at the non-symmetric l = (1,0,1,0,0,0,2) |
| A3 `a3_tree31.py`, `oracle.cpp` | M = 2, h = 2, n = 31: exact average over all 2^31 sign patterns, then minimisation over all real l | best constant 0.56974 for B = 2 (bound 0) and 0.88966 for B = 3 (bound 5/9) |
| A4 `a4_partitions.py` | SAT search for a partition without a bad set, nine cases up to n = 1093, among them M = 2 with h = 1, 2, 3, 4 | none exists, as (b) says; control with M + 1 colours: a good colouring exists, except in the two cases where every set of size h + 1 is bad |
| A5 `a5_full_instance.cpp` | M = 2, h = 12, B = 6: every word and every colour sequence, exact laws, n = 33,554,431 | min P(G_w = 1) = 0.5413, bad sets of ratio at most 6/13 |
| A6 `a6_complex.py` | complex version, K = 4 and 6 exact, K = 8 numerical | energy identity exact under the law of omega(r) for all phase choices; the RS bound was never violated |
| A7 `a7_parameters.py` | parameter inequalities of Theorems 1 and 1C and the bookkeeping of Proposition 4 | exact on 20,294 triples (gamma, M, beta), no failure |
| A8 `a8_koethe.py` | Lemmas 7.3, 7.4, 7.5 and the key estimate in l_1(l_infinity) | 60 random systems and 400 weight matrices, no failure |
| A9 `a9_eriksson_system.py` | the seeded system of [E] itself | satisfies RS with s/(s+1) exactly as in 5.3; five trees |

- **Attempts to violate (a).** A2 (exactly) and A3 (up to rounding) minimise over all real coefficient vectors, so for
  these trees no violation exists. The true constant is always at least as good as the claimed bound.
- **Attempts to violate (b).** A1 and A4 cover all partitions for the trees listed, and no good one exists.
- **A concrete counterexample.** The system in A5 has 33,554,431 unit vectors and satisfies RS with constant 0.541. In
  every partition into two sets, one set contains 13 vectors whose sum has norm at most 6.

### 4.3 Machine check

`audit2/BL105.lean` (789 lines, Lean 4.36.0, Mathlib commit fc4f59e5, SHA-256
`9c743015322166ed971d03c218ec1f972af2b7b63445603f49d126ac7dc46e69`) compiles without errors, warnings or `sorry`. The
kernel replay with `leanchecker` passes. All results depend only on the axioms propext, Classical.choice and Quot.sound.

- `StrongElton K gamma` states 10.5 for one value of gamma: there are M and beta > 0 such that every finite family of
  unit vectors in every Banach space over K with RS_gamma splits into M classes with lower l_1-constant beta.
- `not_strongElton`: for 0 < gamma < 1 this is false, for K = R and for K = C (Theorems 1 and 1C).
- `tree_system`: the finite form, with unit vectors in l_infinity^N and a set L in one class with ||sum_L x_i|| < beta
  |L|.
- `strongElton_one`: for gamma = 1 it is true (Remark 1.1; this also tests the definition).
- `corollary2`: the transfer statement of Corollary 2.
- `complex_copies`, `corollary2_complex`: the remark in the Appendix.

The file was written by the auditor (AI). Lean checks the proofs; a reader has to check only that the definition of
`StrongElton` (8 lines) says what Problem 10.5 says. Corollary 3, Proposition 4, Theorem 5 and Corollary 6 are not
formalized.

## 5. Credit

### 5.1 What the claim says about [E]

[E] = L. Eriksson, "A uniformly bounded subgaussian orthonormal system with no finite Sidon cover (Bourgain-Lewko
Problem 10.4)", AIRR ARR-2026-2BW50K12FP9PRBJT v1. I read all four pages and the landing page.

- The claim says at the very top that the construction is taken from [E]. This is correct: the tree of colour histories,
  the gated state with one coordinate per colour, and the path that follows a colouring are Sections 2 and 3 of [E].
- Date and status are correct. The landing page says "Working paper - not yet screened for the AIRR collection" and "Not
  peer reviewed"; the deposit is recorded on 15 December 2026, 15:57 UTC.
- The quotations of Theorem 1 and of the passage in Section 3 about "the author's manuscript The Bourgain-Lewko
  partition problem for unit vectors has threshold one, on Problem 10.5" are accurate.
- The claim calls [E] "AI-generated according to its own AI statement". The statement says "Developed with OpenAI
  GPT-6.3 Astra under Lluis Eriksson", so "AI-assisted, under a named author" is more exact (F5).
- I did not look for the announced manuscript or for other papers of this author, as instructed.
- After my own checks were finished I read Sections 6-8 of `targets/ons-p370/AUDIT-eriksson.md`, another worker's audit
  of [E]. It finds [E] correct as an answer to Problem 10.4. Nothing in this report was changed because of it.

### 5.2 Pisier is missing

G. Pisier, "A note on Sidon sets in bounded orthonormal systems", J. Fourier Anal. Appl. 25 (2019), 995-1007,
arXiv:1704.02969. The proof of his Theorem 1 uses S_n = S_{n-1} + eps_n 1_{A_{n-1}} with A_n = {|S_n| <= a_n}. This is
the tree for M = 1, with radii a_n in place of the fixed radius B. After Remark 6 he asks whether bounded subgaussian
martingale difference sequences are finite unions of Sidon sequences, and writes: "we believe that a more involved one
with values in {-1, 0, 1} as in (4) but with a more subtle choice of the predictable sets A_{n-1}, should yield a
counterexample." [E] cites this. CONSTRUCTOR2.md does not, although the sheet of P370 quotes it.

### 5.3 How much is already in [E]

[E] uses X_w = 1_{H_w} eps_w. Here H_w depends on a seed z and on earlier signs, P(H_w) = p = s/(s+1), and every X_w has
sup norm one. Fix z and put eps_w = sgn(l_w) r_w. Then sum l_w r_w X_w = sum |l_w| 1_{H_w}, and averaging over z and r
gives

    E_r || sum_w l_w r_w X_w ||_inf  >=  p |l|_1 .

By (3) of [E], every M-colouring has a one-coloured set L of size m such that

    || sum_L X_w ||_inf  <=  max{ 1, ceil(sqrt(sM(m-1))) }  =  o(m) .

Since s is arbitrary, 10.5 fails for every gamma < 1. So [E] together with this two-line remark gives Theorem 1, and the
sequence (X_w) is also a sequence as in Corollary 3. The one-point evaluation is the claim's Proposition 5.1. [E] does
not contain it, but the announced manuscript may.

**Fair attribution.** The negative answer to 10.5: Eriksson's construction, realising a suggestion of Pisier. New in
CONSTRUCTOR2.md, as far as I can see: the first written proof for all gamma < 1 that we have, the version for complex
scalars, Corollary 2, and Proposition 4(b). Theorem 5 carries known arguments (Dor, Rosenthal, Bourgain and K. Ball)
over to lattices, as sketched in AUDIT.md, remark S1; the claim says so.

## 6. Literature check

**Result: I found no published answer to 10.5, positive or negative, from before 19 December 2026**, apart from the
announcement in [E].

- **Works citing [BL].** OpenAlex lists 14 and Semantic Scholar 21 entries (with duplicates). They are by Pisier,
  Breuillard and Pisier, Astashkin, Bakas, Talagrand (a book chapter), Limonova, Malykhin and Temlyakov, Kashin, and
  Lewko. None of those I could read treats 10.5. M. Lewko, arXiv:2606.06669 (2026), concerns Sidon sets in groups of
  bounded torsion and mentions neither 10.4 nor 10.5. Pisier 2019 regards the partition question 10.4 as open.
- **Works citing Elton's theorem.** I went through the titles of the works citing Elton 1983 (42), Talagrand 1992 (25)
  and Dilworth-Kutzarova 2001 (2), and searched two recent arXiv papers in full text. None is about partitions.
- **A false lead.** An automatic search summary claimed that S. J. Dilworth and D. Kutzarova, Israel J. Math. 124
  (2001), 215-220, answers the problem negatively. I read the paper. It concerns the size of the subset in the almost
  isometric part of Elton's theorem and says nothing about partitions.
- **Related open question.** M. Lewko, MathOverflow 220321 (October 2015), asks for a partition version of the
  Sauer-Shelah lemma, the analogue of 10.5 for sets of signs. It has no answer there.
- **Other searches.** arXiv API, the local arXiv metadata from 1 November 2026, the local PALOMAR and HEXAGON lists, and
  web searches gave nothing further.
- **How far I read.** Full text searched: Pisier, arXiv:1602.02430, 1607.01053, 1704.02969 and 1705.08680; Lewko 2026;
  the two papers citing Elton (arXiv:2507.03338, 2609.35899). For the other citing works I read titles or abstracts
  only. Not accessible: the book chapters of Astashkin (2020) and Talagrand (2021), and Maurey-Pisier 1976.

## 7. Verdict

**Problem 10.5: answered negatively for every gamma < 1. Theorem 1: VALID. Theorem 1C: VALID.** The other verdicts are
in the table of Section 0. No proof has to change.

**Fixes**

- **F1 (credit, needed).** Cite Pisier 2019 (Theorem 1 and the problem after Remark 6) as the source of the idea (5.2).
- **F2 (citation, needed).** Replace "[HV] T. Hytonen, M. Veraar" by S. Kwapien, M. Veraar, L. Weis, "R-boundedness
  versus gamma-boundedness", Ark. Mat. 54 (2016), 125-145, arXiv:1404.7328. Lines 125, 128, 167, 205, 352, 497, 501,
  593, 614, 633, 639.
- **F3 (citation, needed).** L. 167: the theorem is quoted there from Maurey-Pisier, not proved, and no scalar field is
  named. L. 128, 593, 614 and 639 also say that this paper works over the reals; it does not say so.
- **F4 (credit wording).** Say in Remark 2.3 that the systems of [E] give every gamma < 1 by the argument in 5.3, and
  not only "one small gamma".
- **F5 (wording).** L. 9, 63 and 601: "AI-assisted, under a named author" instead of "AI-generated".
- **F6 (wording).** L. 396: the example "L_p" needs p < infinity.
- **F7 (optional).** Remove the restrictions for complex spaces in Corollaries 2(i) and 6(b) with the argument in the
  Appendix.

**Residual doubt.** It is small for Theorems 1 and 1C: the proof is one page and is confirmed in Lean and by exact
computation. For Corollaries 2(i) and 6 it lies in two classical theorems that the claim and I know from secondary
sources only (Maurey-Pisier; finite cotype and concavity for lattices). All checks so far were done by AI systems.

**Recommended status for P371:** solved, negative answer (claimed, unrefereed), credited to Eriksson. The verdict line
OPEN and the item "What remains: the problem" on the sheet have to be changed.

## 8. Suggested sheet text

The answer is negative for every gamma < 1, for real and for complex scalars: for all gamma in (0,1), M >= 1 and beta >
0 there are finitely many unit vectors x_1, ..., x_n in some l_infinity^N that satisfy the hypothesis with this gamma,
such that for every partition of {1, ..., n} into M sets, some A_j contains a set L with ||sum_{i in L} x_i|| < beta
|L|; for gamma = 1 the answer is trivially positive. The construction, a tree indexed by colour histories with
predictable gates, is due to L. Eriksson, who introduced it for Problem 10.4 (AIRR working paper
ARR-2026-2BW50K12FP9PRBJT, 15 December 2026, AI-assisted, unrefereed) and announces there a manuscript on Problem 10.5
that we have not seen; G. Pisier had suggested this type of construction (J. Fourier Anal. Appl. 25 (2019), 995-1007,
problem after Remark 6). Our proof for all gamma < 1 is AI-generated and unrefereed; it passed an independent AI audit,
and the statement is verified in Lean 4 for both scalar fields.

The same text in LaTeX:

```latex
The answer is negative for every \(\gamma<1\), for real and for complex scalars: for all \(\gamma\in(0,1)\), \(M\ge1\) and
\(\beta>0\) there are finitely many unit vectors \(x_1,\dots,x_n\) in some \(\ell_\infty^N\) that satisfy the hypothesis with
this \(\gamma\), such that for every partition of \(\{1,\dots,n\}\) into \(M\) sets, some \(A_j\) contains a set \(L\) with
\(\bigl\|\sum_{i\in L}x_i\bigr\|<\beta|L|\); for \(\gamma=1\) the answer is trivially positive. The construction, a tree
indexed by colour histories with predictable gates, is due to L.~Eriksson, who introduced it for Problem 10.4 (AIRR working
paper ARR-2026-2BW50K12FP9PRBJT, 15 December 2026, AI-assisted, unrefereed) and announces there a manuscript on Problem 10.5
that we have not seen; G.~Pisier had suggested this type of construction (J. Fourier Anal. Appl. 25 (2019), 995--1007,
problem after Remark~6). Our proof for all \(\gamma<1\) is AI-generated and unrefereed; it passed an independent AI audit,
and the statement is verified in Lean~4 for both scalar fields.
```

Optional fourth sentence: "The answer stays negative inside c_0 and inside every real Banach space without finite
cotype; in a Koethe function space of finite cotype it is positive, with constants that depend on the space."

## Appendix. A side remark of the auditor

This is not part of the audited claim and no human has reviewed it. It is checked in Lean (`complex_copies`,
`corollary2_complex`), except for the Maurey-Pisier theorem, which enters as a hypothesis.

**Remark.** If a complex Banach space X, regarded as a real space, contains the real l_infinity^m's rho-uniformly for
every rho > 1, then it contains the complex l_infinity^m's rho-uniformly for every rho > 1. So, by the Maurey-Pisier
theorem for real spaces, Corollary 2(i) holds for every complex Banach space without finite cotype and every gamma < 1,
and 2/pi can be replaced by 1 in Corollary 6(b).

*Proof.*

- Take a real-linear J with ||a||/2 <= ||Ja|| <= ||a|| and put x_i = 2Je_i. Then ||x_i|| >= 1, and splitting into real
  and imaginary parts gives ||sum a_i x_i|| <= 4 whenever all |a_i| <= 1, a_i complex.
- James's blocking argument: suppose n^2 vectors x_ij of norm >= 1 satisfy ||sum a_ij x_ij|| <= K^2 for |a_ij| <= 1.
  Either some row satisfies the same bound with K, or every row i has a combination y_i = sum_j b_ij x_ij with |b_ij|
  <= 1 and ||y_i|| > K, and then the n vectors y_i/K satisfy the bound with K.
- Iterating k times replaces 4 by 4^{1/2^k}, which is below 1 + eps for large k.
- If n vectors of norm >= 1 satisfy the bound with K = 1 + eps, then for max |a_i| = |a_1| = 1 changing the signs of
  a_2, ..., a_n and adding gives 2 <= ||sum a_i x_i|| + 1 + eps. So the span is a complex copy of l_infinity^n with
  distortion at most (1 + eps)/(1 - eps).
