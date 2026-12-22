# P027, second hostile audit

*AI-generated (an AI agent working alone, no sub-agents). Not a human check, not a referee report.*

- **Object.** `papers/p027-disc-algebra-operators-into-b-l2.tex`, 11 pages, 463 lines, sha256 `d1d2793fed479ab340395694297c323972574b08b925194f10cf3f478a05673b` (PDF sha256 `4c08bb30dc188f01e62800ed0b60f97ab4fc2ec187bd6f75d8956770ca60c082`). Frozen copy: `audit-second/paper-frozen.{tex,pdf,txt}`. Unchanged when this report was written.
- **Sheet.** `problems/p027-operators-b-l2-extend-c-t/problem.tex` as of 22 December 2026, 13:08 UTC.
- **Independence.** Before the first verdict I did not open `AUDIT.md`, `BLIND.md`, `NOTE.md`, `LOG.md`, `CONSTRUCTOR.md`, `CHANGES-SINCE-AUDIT.md`, `SHEET-TEXT.md`, `audit/`, `checks/` or `paper-versions/`. I saw some file names of `audit/` in a directory listing. Sections 0-9 are the first verdict; Section 10 was written afterwards.
- **Work folder.** `audit-second/` (scripts `t1`-`t9` with their output; one core).
- First verdict: 22 December 2026, sent at about 16:25 UTC. The version sent is kept as `audit-second/AUDIT-SECOND.first-verdict.md`.

## 0. Verdict

**VALID WITH MINOR FIXES.**

I read every line of Sections 2-6 three times and recomputed every constant. I found no error and no gap in the proofs. Theorem 1(i) and (ii) are proved as stated. The theorem answers the case X = B(l^2, l^2) of Bourgain's question in the negative.

Two further arguments support this. I found them during this audit, and they do not repeat the proof of the paper:

1. A dual proof of Proposition 5 with a test function instead of the theorem of F. and M. Riesz. It gives the same constants (Section 5.1).
2. A second proof of Theorem 1(i) in which the test function is written down explicitly. It uses neither Paley's inequality nor the theorem of F. and M. Riesz nor the Hahn-Banach theorem (Section 5.2). I tested it numerically in a limit case up to n = 10^4 (`t7`).

Changes that I ask for: one wording (the remark on the size of d). Two citations are optional. The largest remaining risk is not the proof but the novelty claim, which the paper already restricts ("as far as we know", list of sources not seen).

## 1. Claim as stated

> Theorem 1. (i) There is a bounded linear operator u: A -> B(l^2) that has no bounded linear extension C(T) -> B(l^2). (ii) There is an absolute constant c > 0 such that for every integer d >= 3 there is an operator u_d: A -> M_d with ||u_d|| <= 1 such that every extension U: C(T) -> M_d of u_d satisfies ||U|| >= c (log d)^{1/2} (log log d)^{-3/2}.

## 2. Does it answer the question of the sheet?

| Sheet (Bourgain, Acta Math. 152 (1984), p. 30, Remark (4)) | Paper |
|---|---|
| "determine for what spaces X it is true that any operator from A into X can be extended to C(Pi)" | not answered; the paper says so |
| "The case X = B(l^2,l^2) is unsettled" | Theorem 1(i): the property fails for this X |
| Question on the sheet: "Do operators from the disc algebra into B(l^2) extend to C(Pi)?" | No, not all of them |

A is the closed span of 1, z, z^2, ... in C(T) with the supremum norm, "operator" is bounded linear operator, "extension" is bounded linear extension. These are the notions of the source. I compared the quotation with the journal text (OCR), p. 30: it is exact. The question is about bounded extensions, and the paper excludes bounded extensions, not only completely bounded ones. So this is the question as it stands, for X = B(l^2,l^2). The statements in "Our progress" on the sheet agree with the paper; the reference to "Corollary 14" is correct.

## 3. Step-by-step check

Numbers as in the PDF (Lemmas 2, 3, 4, 6; Proposition 5; Remark 7; Propositions 8, 10; Corollaries 9, 11, 12, 14; Theorem 13).

| Step | Result | What was checked |
|---|---|---|
| (2.3), values at roots of unity | OK | deg g < nN/2, so \|g\|^2 has degree < nN and its mean over G_n is its integral. (1/N) sum = n times the mean. |
| Lemma 2, moment bound | OK | E\|<h,w>\|^{2p} <= p! N^{-p} from the Gaussian vector and Jensen; sum 2^{-p} = 2. |
| Lemma 2, union bound | OK | 2^N e^{-N tau/2} = (2e^{-6}/n)^N, net 5^{2N} = 25^N, C(nN,N) <= (en)^N; product (50 e^{-5})^N = 0.337^N < 1. This holds for every N >= 1. Net argument: \|\|T_S\|\| <= 2 tau^{1/2}; 4 tau = 48 + 8 log n <= 48(1 + log n). |
| Lemma 2, from sets to weights b_s | OK | t_s <= t outside S and t_s >= t in S; the sign of each term is right; uses only sum b_s <= N. |
| Lemma 3 | OK | 48^{1/2} < 7. E_n(b)_s = <a_s, b* e_s>. The Hilbert-Schmidt norm uses N columns. E_nJ_n = id because the a_s are unit vectors. Both maps are complex linear. |
| Lemma 4 (Paley) | OK | D_j = [4^j/2, 4^j] are disjoint because 4^{j+1}/2 = 2*4^j. Constant 2. |
| Proposition 5, norm of w | OK | First norm: \|\|rho\|\|_1. Second norm: only the coefficients at k >= 0 matter. |
| Proposition 5, averaging | OK | See Section 4.2. |
| Proposition 5, end | OK | \|\|h\|\|_1 <= K + M, h in H^1_0, h^(4^j) = Phi(z^{-4^j}) - rho^(-4^j); K + 2(K + M) = 3K + 2M. |
| Lemma 6, measure mu | OK | Fourier coefficients ik/(2 nu) for \|k\| <= nu, total variation <= 1; I_1 = 1/(2 nu), I_0 = 0, I_p = 0 for 2 <= p <= nu. |
| Lemma 6, coefficients | OK | The k(eps) are pairwise different; sigma = -1 selects them; \|eps\| = 1 gives exactly the numbers -4^j; for \|eps\| > nu the bound is 2^{1-\|eps\|} <= 2^{-nu} <= n^{-1/2}. Degree < N/3. |
| (3.5) | OK | nu <= 1 + (log n)/(2 log 2) <= 1 + log n. |
| Theorem 1(ii) | OK | 14 = 7*2, 42 = 3*14, 168 = 4*42. n_0 >= 256. n <= log d < 2n for n > 16. For d < d_0 the operator f -> f^(0)e_11. The constant c = 1/300 is admissible (`t8`: n_0 = 33358, log d_0 = 46256). |
| Theorem 1(i) | OK | Block diagonal sum and compression to one block. No closed graph or uniform boundedness argument is needed. |
| Remark 7(1) | OK | \|\|x\|\| <= n^{1/2} max\|x_s\| and Hahn-Banach in each coordinate. |
| Remark 7(2) | OK | One amplitude: coefficients 2(a/2)^{\|eps\|}, \|eps\| odd. Two products: factor 1 - i*prod(-i eps_j), equal to 0 at 4^j and to 2 at -4^j. \|\|rho\|\|_1 <= 2 + 2^{1/2} < 4. |
| Proposition 8, Corollary 9 | OK | (1)<=>(2): the adjoint is the restriction map. (1)<=>(3): A* = L^1/H^1_0 + singular measures. (4)=>(1) uses the extension theorem for subspaces of the operator space MAX(C(T)); [Pi12, Theorem 13.3] is stated for arbitrary subspaces of B(H), so this is allowed. |
| Proposition 10 | OK | From lambda/2 - 4 <= 6K delta lambda and 4 <= 4 delta lambda follows 1/2 <= (4 + 6K) delta. |
| Corollary 11(a), (b), (c) | OK | (c): e(j(x)) = x because the weights N\|J\| have sum 1; \|\|j\|\| <= 2^{1/2}, \|\|e\|\| <= 1 (also tested, `t9`). |
| Corollary 12 | OK | The formula for w_n on H^infinity; restriction to C(T). |
| Theorem 13 | OK | delta(1) = 0; delta(e^g) = delta(g) pi_2(e^g); Re g = b; constant 2e. |
| Corollary 14 and the last paragraph | OK | T^k has the corner k Gamma T_2^{k-1}. Pisier's operators have the stated form ([Pi97, Section 1, Corollary 1.2]). |

## 4. The points named in the task

### 4.1 The operators and their norm

The construction contains no Hankel or Foguel matrix, no operator-valued BMO, no Carleson embedding and no Schur multiplier. It is f -> (rho*f)(s), a family of nN numbers, followed by the map J_n, which multiplies the rows of a fixed matrix by these numbers. So the usual sources of error with operator-valued BMO do not occur. (BMO occurs only in Corollary 11(c), scalar and dyadic.)

Dependence on d: ||J_n|| <= 7(1 + log n)^{1/2}, ||E_n|| <= 1, ||w_n|| <= 2, lower bound n^{1/2}/(2(1 + log n)) - 4 with the factor 1/3, and n <= log d <= 2n. No other constant depends on n or d.

The factor log n in Lemma 2 has the right order. Let a_s be any unit vectors, let h be uniformly distributed on the sphere, and let q be the number with P(|<h,a_s>|^2 > q) = 1/(2n); q is about log(2n)/N. The expected number of s with |<h,a_s>|^2 > q is N/2. So there is an h with at least N/2 such indices, and with b_s = 1 on N/2 of them the sum is at least qN/2, about (1/2)log(2n). So a construction of this form cannot do better, and the paper does not claim more.

### 4.2 The lower bound

- *Is the averaged object still an extension?* The paper averages only the scalar functional Phi(f) = (1/nN) sum_s V(f_s)_s. For f in A every term is (rho*f)(1), so Phi(f) = (rho*f)(1). For general f in C(T), Phi is linear and bounded by K.
- *Weak\* compactness* is not used: the average is over a finite group. (The sentence "We may assume that it commutes with rotations" in Section 1 is only the idea; the proof does not use it.)
- *Both norms of X_n are used.* The first gives |Phi(f)| <= K||f||, the second gives |Phi(z^k)| <= n^{-1/2}K for every integer k, also for negative k. The second bound is where the extension, and not only the operator on A, enters.
- *Complete boundedness* is used nowhere in Sections 2-4. Every extension that is excluded is only assumed to be bounded.

### 4.3 From matrices to B(l^2)

One operator u = sum of blocks, ||u|| = sup ||u_{d_k}|| <= 1. An extension U of u gives, by compression, extensions of all blocks with the same bound ||U||. So ||U|| >= k for all k. The Hilbert space sum of the C^{d_k} is separable, so B of it is B(l^2).

### 4.4 Is there a contradiction with a published theorem?

I found none. For each theorem I give the exact reason.

1. **Bourgain, finite cotype** (Corollary 2.8). X_n contains l^infinity_N isometrically, so its cotype constants are not bounded. Quantitative version: replace the first norm of X_n by the normalized L^q(G_n) norm. Then Bourgain's theorem requires an extension with a constant C(q) that does not depend on n. There is one: f -> P_+(rho*f), with constant Cq. For q of order n the L^q norm is equivalent to the maximum, and then the constant is Cn, which is larger than n^{1/2}.
2. **Bourgain, finite rank** (Corollary 2.6(i)). The rank of w_n is less than N, and C log N is of order n >= n^{1/2}/log n. So (ii) is below the known upper bound C log d.
3. **Bourgain, Theorem 2.5** (extension with constant C||T|| log(pi_2(T)/||T||)). This is my main consistency test (`t2`). Let R = ||P_+rho||_2. One finds R <= pi_2(w) <= R + 2. So Theorem 2.5 and Proposition 5 together force n^{1/2} kappa <= C(1 + log R) for *every* rho that satisfies (3.1) with a fixed M. If this inequality were false for one rho, one of the two theorems would be wrong. It is true: the weak type bound for P_+ and ||P_+rho||_2 = R give ||P_+rho||_1 <= C(1 + log R), and then Paley's inequality applies. Exact values of n^{1/2}kappa/(1 + max(log R, 0)) for the three kernels of the paper: at most 1.64 for all n that I computed (n up to 4096, 16384 and 65536), and falling from n = 16 on (0.0065, 0.16 and 0.25 at the largest n).
4. **Spaces L^1, l^1, l^2, cotype 2.** Covered by 1. *Dual spaces:* no theorem says that operators from A into every dual space extend. For a dual space weak* compactness only reduces the question to finite-dimensional pieces. Corollary 11(a) is a dual Banach lattice without the property, and this is consistent.
5. **Bourgain, bilinear forms** (Section 6, Remark (2)): the map from the projective tensor square of A to that of C(T) is an embedding. By Proposition 8 this follows from the cases Y = A and Y = C(T), where Y* has cotype 2. Here Y = S_1, and Y* = B(l^2) has no finite cotype. In the same way operators l^infinity_r -> L^1/H^1_0 lift, because the dual l^1_r has cotype 2.
6. **Kislyakov.** The positive theorems in [Ki91] and [GK01] need finite cotype, p-summing operators or finite rank. His theorems on operators defined on reflexive subspaces of L^1/H^1 have values in H^infinity or similar spaces; that is another problem.
7. **B(l^2) is injective only for completely bounded maps.** By Theorem 1 the operator u is not completely bounded. The converse conclusion would be wrong: a map that is not completely bounded can have a bounded extension. The syntheses of several web searches state this wrong conclusion ("not completely bounded, hence not extendable to C(T)"). The paper does not make this mistake; it shows in Section 6 that Pisier's homomorphism does have a bounded extension.
8. **Pisier 1997; Davidson-Paulsen 1997.** They concern the completely bounded norm of functional calculi. By Corollary 14 these maps extend. Conversely u is not a homomorphism.
9. **Bourgain, Israel J. Math. 54 (1986)** (similarity constant at most M^4 log n for polynomially bounded operators on an n-dimensional space). It is for homomorphisms, and its size log n is not below the bound in (ii).
10. **Haagerup-Pisier, Canad. J. Math. 41 (1989).** Corollary 2.9: if A_0 is a C*-subalgebra of a C*-algebra B_0, then every operator from A_0 *into* H^infinity extends to B_0 with the same norm. Here the space of analytic functions is the target, not the domain. The factorization and lifting theorems for H^1(X), X the predual of a von Neumann algebra, concern functions with values in X. Neither statement is about operators from A into B(H).
11. **Pisier, Interpolation between H^p spaces and non-commutative generalizations II** (Rev. Mat. Iberoamericana 9 (1993), Theorem 1). This is the closest positive theorem that I found, and the paper does not cite it. If u: H^1 -> L_1(mu) has a bounded extension to L^1 and a bounded extension from L^infinity to L_infinity(mu), then *one* operator extends u with both bounds. Proposition 5 says that this fails for the pair (L^2, L^infinity). There is no contradiction. Pisier's theorem uses the maximal inequality ||sup|u(x_i)| ||_1 <= C||sup|x_i| ||_1 on H^1, and every bounded operator on L^1 satisfies it. On L^2 the small bound of order n^{-1/2} is only an operator norm. In the maximal inequality on L^2 the best constant for convolution with rho is ||rho||_1, and this is not small.
12. **Complemented subspaces of B(l^2).** Theorems that force a complemented subspace of a C*-algebra to be a Hilbert space need finite cotype or non-trivial type. X_n contains l^infinity_N isometrically, so they do not apply.
13. **Maximal operator spaces.** Corollary 9(iii) would contradict the statement "MAX(F) is a subspace of MAX(X) for every subspace F of X". This statement is false, although the synthesis of one web search ascribes it to V. Paulsen, Proc. Edinburgh Math. Soc. 39 (1996), 309-323. The text of that paper says the opposite (remark before Corollary 2.5): for x_ij in F the norm in M_n(MAX(F)) can be larger than in M_n(MAX(X)). T. Oikhberg, *Subspaces of maximal operator spaces*, Integral Equations Operator Theory 48 (2004), 81-102, does not mention the disc algebra (full text searched).

### 4.5 Reformulation

Let W be the Wiener algebra of absolutely convergent Fourier series. The core of the proof says that the couple (A, A \cap W) is not K-closed in (C(T), W) in the sense of Pisier. For t = n^{-1/2} there is F in A with K-functional at most 3 for (C(T), W) and at least (n^{1/2}kappa - 4)/2 for (A, A \cap W). For small n one can test this with certificates (`t4`-`t6`): for weights eps = 0.25 and 0.18 and frequencies up to 4^6 the quotient of the two K-functionals is at least 1.49 and 1.54. This shows that the effect is real for small degree. It does not show that the quotient is unbounded.

## 5. Two proofs that do not repeat the paper

### 5.1 Dual proof of Proposition 5

By Paley's inequality and duality there is F_0 with ||F_0||_infinity <= 2, F_0^(-4^j) = n^{-1/2} for 1 <= j <= n, and all other negative coefficients 0. (Take Fejer means to get a polynomial; the constants are the same in the limit.) Then F = F_0 - n^{-1/2} sum_j z^{-4^j} is in A. Let V be an extension of w with norm K and let Phi be the average as in the paper. Then

- |Phi(F)| <= 2K + n^{-1/2} * n * n^{-1/2}K = 3K,
- Phi(F) = (rho*F)(1) and |(rho*F)(1)| >= n^{1/2}kappa - 2M if the numbers rho^(-4^j) are equal to kappa (in general choose phases).

So 3K >= n^{1/2}kappa - 2M, the inequality of Proposition 5.

### 5.2 Theorem 1(i) with an explicit test function

Let n >= 64 and a = 2n^{-1/6} <= 1. Choose integers q_1 < q_2 < ... < q_n and trigonometric polynomials P_1, ..., P_n one after the other. P_1 = n^{-1/2}z^{-q_1}. If P = P_{j-1} is known, put g_j = -P^2/max(|P|^2, 1/n). This is a continuous function with |g_j| <= 1. Choose a trigonometric polynomial G_j with |G_j - g_j| <= 1/n, then q_j >= 4q_{j-1} with q_j > deg G_j, and put

  P_j = P_{j-1} + n^{-1/2}(z^{-q_j} + G_j z^{q_j}).

*Bound.* Let v = z^{q_j}. If |P| >= n^{-1/2} and P = |P|e, |e| = 1, then conj(v) + g_j v = -2ie Im(ev), which is orthogonal to P in the plane. So the square of the modulus grows by at most 4/n. If |P| < n^{-1/2}, the new modulus is at most 3n^{-1/2}. The function x -> (x^2 + 4/n)^{1/2} is 1-Lipschitz, so the errors of the G_j, at most n^{-3/2} in each step, only add up; their sum is at most n^{-1/2}. Hence |P_n| <= (4 + 5/n)^{1/2} + n^{-1/2} <= 3.

*Analyticity.* F = P_n - n^{-1/2} sum_j z^{-q_j} = n^{-1/2} sum_{j>=2} G_j z^{q_j} is a polynomial in z.

*Kernel.* rho = 2 int zeta prod_j(1 + a Re(zeta z^{q_j})) dm(zeta), as in Remark 7(2) with q_j in place of 4^j. The sums sum_j eps_j q_j with eps_j in {-1,0,1} are pairwise different because q_j >= 4q_{j-1}. So ||rho||_1 <= 2, rho^(-q_j) = a, and all other coefficients are at most a^3/4 = 2n^{-1/2}.

*Conclusion.* Let N >= 2 deg rho and define X_n, B_n, J_n, E_n with this N; the proofs of Lemmas 2 and 3 work for every N >= 1. The operator w(f) = ((rho*f)(s))_s has norm at most 2 from A to X_n. For an extension V with norm K and the average Phi of the paper, |Phi(F)| <= 3K + K = 4K, and |Phi(F)| = |(rho*F)(1)| >= n^{1/2}a - 6 = 2n^{1/3} - 6. So K >= (2n^{1/3} - 6)/4, and the operator J_n w/(14(1 + log n)^{1/2}) of norm at most 1 has only extensions of norm at least (2n^{1/3} - 6)/(56(1 + log n)^{1/2}). This tends to infinity, and block sums give (i).

This proof gives no control of d. It uses only approximation by polynomials, Riesz products and Lemmas 2 and 3.

*Test* (`t7`, limit case of independent variables on T^n): max|P_n| <= 2 always (found: 1.43-1.85), and the lower bound for K divided by the bound for the norm of w is 1.66 for n = 256, 2.87 for n = 1000, 6.71 for n = 10000. The extension f -> rho*f has norm at most n^{1/2}a = 12.7, 20, 43.1 there, so the lower bounds are consistent with an existing extension.

## 6. Computations

All scripts are in `audit-second/`. I wrote them without seeing the scripts of the project.

| Script | What | Result |
|---|---|---|
| `t1_constants.py` | Lemma 2 for N = 16, 32, 64, n <= 32 (search for bad h); Lemma 6 for n <= 6 by FFT; size of d | largest sums 3.2-8.0, bound 48-214; rho^(-4^j) = 1/(2 nu) up to 1.3e-13; other coefficients <= n^{-1/2}; \|\|rho\|\|_1 <= 0.82 |
| `t2_bourgain25.py` | inequality forced by Bourgain's Theorem 2.5 (4.4, no. 3) | holds, n up to 65536 |
| `t3_dual.py` | dual proof with explicit functions, n = 2..7 | identity Phi(F) = (rho*F)(1) and the bounds hold; for n <= 7 the lower bound is still smaller than the norm |
| `t4`, `t5`, `t6` | K-functionals with primal and dual certificates | quotient >= 1.54, see 4.5 |
| `t7_explicit.py` | explicit test function, n up to 10000 | see 5.2 |
| `t8_size.py` | size of d, constant c | see 7.3 |
| `t9_bmo.py` | Corollary 11(c), n = 1, 2, exact BMO norm for finitely many levels | e(j(x)) = x up to 2e-15; largest \|\|j(x)\|\|/\|\|x\|\| 1.19 (bound 2^{1/2}); largest \|\|e(b)\|\|/\|\|b\|\| 1.00 (bound 1) |

Not possible: a direct numerical test of Theorem 1(ii) with matrices. The bound exceeds 1 only for astronomically large d.

## 7. Credit, literature, Provenance, size of d

### 7.1 Citations read at the cited place

All agree with the paper: [Bo84] Theorem 0.2 (p. 5), Corollaries 2.6(i) and 2.8 (p. 20), Remarks (2) and (4) (p. 30), Section 6 Remark (2) (p. 45), Added in proof (p. 46), all in the OCR text; [GK01] Section 3 (p. 10), Theorem 6.1; [Ki91] Theorem 1.5.7 (p. 27); [Kou90] Proposition 2.3, Section 6.a, proof of Proposition 6.2; [Pi92] p. 2 and Final Remarks 1); [Pi97] Theorems 0.1, 1.1, Corollary 1.2, Section 1, remarks after Theorem 2.2, Remark 3.1; [Pi12] Theorem 13.3; [DP97] Section 1.2 (OCR text). The volume, year and page numbers of [Bo84], [Kou90], [Pi92], [Pi97], [Pi12] agree with Crossref.

### 7.2 Novelty

About 30 web searches: the question itself; the dual forms S_1 -> L^1/H^1 and A (x) S_1; MAX(A) in MAX(C(T)) and submaximal operator spaces; quantitative forms; simultaneous extension and K-closedness; Kislyakov, Blower, Paulsen, Davidson. No earlier answer found. One automatic synthesis claimed that a failure of K-closedness for the Wiener algebra is in Kislyakov-Xu, Algebra i Analiz 8:4 (1996). I opened that paper (OCR of the Russian text): the introduction and the text contain nothing of this kind.

Not cited in the paper but related: Pisier II (4.4, no. 11), and G. Blower, Studia Math. 131 (1998), 179-188, Theorem 1.2(iii). Blower extends the functional calculus of Foguel-Hankel operators to L^infinity under a Carleson condition and a BMO condition on the symbol. By his Theorem 1.2(i) the operators are then similar to contractions, so for scalar functions the extension also follows from the dilation theorem. Corollary 14 of the paper is more general for scalar functions.

Also related, only the abstract read: W. S. Cohn, S. H. Ferguson, R. Rochberg, *Boundedness of higher order Hankel forms, factorization in potential spaces and derivations*, Proc. London Math. Soc. (2001), on derivations of the disc algebra with values in Hankel forms. By the abstract this is a different statement from Theorem 13.

The credit paragraph is fair. It claims as new only the operators w_n and the use of X_n, and it says that Lemma 3 may be known.

### 7.3 Size of d

`t8_size.py`:

| Bound | exceeds 1 for log d > |
|---|---|
| (4.2) as printed | 6.67e7 |
| (4.2) with the exact nu and 4 tau = 48 + 8 log n | 4.48e6 |
| last displayed formula in the proof of (ii) | 5.29e8 |
| same argument, first function of Remark 7(2), a = 2n^{-1/6}, constants of the paper | 7.4e5 |
| the same with 4 tau = 48 + 8 log n | 6.9e4 |

So the sentence "With the constants of our proof the bound exceeds 1 only for log d > 6*10^7" is right for (4.2), but not for every reading of "the constants of our proof". See fix 1.

### 7.4 Provenance

The text calls the proof AI-generated in the abstract and in the Provenance, and says that no human has checked it. The statements about the first version, the second and the third agent can be checked only against the project files; see Section 10.

## 8. Fixes, exact wording

**Fix 1 (asked for; Section 1, "What stays open").**

Old: `With the constants of our proof the bound exceeds~$1$ only for $\log d>6\cdot10^7$.`

New: `The bound \eqref{eq:lower} exceeds~$1$ only for $\log d>6\cdot10^7$.`

Longer version, if wanted: `The bound \eqref{eq:lower} exceeds~$1$ only for $\log d>6\cdot10^7$. With the first function of Remark~\ref{rem:exponent}(2) and $a=2n^{-1/6}$ the same argument gives a bound larger than~$1$ for all $d$ with $\log d\ge8\cdot10^5$.`

**Fix 2 (optional; Section 1, end of the paragraph "The idea").** Nothing is deleted. Add:

`For the pair $L^1(\T)$, $L^\infty(\T)$ the situation is different: by a theorem of Pisier \cite[Theorem~1 and abstract]{Pi93} an operator on $H^1$ that has a bounded extension $L^1(\T)\to L_1(\mu)$ and a bounded extension $L^\infty(\T)\to L_\infty(\mu)$ has one extension that is bounded in both senses. The proof of Proposition~\ref{prop:lower} shows that the analogue for the pair $L^2(\T)$, $L^\infty(\T)$ is false.`

Reference: `\bibitem[Pi93]{Pi93} G.~Pisier, \emph{Interpolation between $H^p$ spaces and non-commutative generalizations, II}, Rev. Mat. Iberoamericana \textbf{9} (1993), no.~2, 281--291; arXiv:math/9212204.`

**Fix 3 (optional; last sentence of Section 6).**

Old: `We did not check whether Theorem~\ref{thm:der} is known.`

New: `For a class of Foguel--Hankel operators that are similar to contractions, extensions of the functional calculus to operator-valued functions in $L^\infty$ are in \cite[Theorem~1.2]{Bl98}. We did not check whether Theorem~\ref{thm:der} is known.`

Reference: `\bibitem[Bl98]{Bl98} G.~Blower, \emph{Multipliers of Hardy spaces, quadratic integrals and Foia\c{s}--Williams--Peller operators}, Studia Math. \textbf{131} (1998), no.~2, 179--188.`

**Sheet.** No change needed.

## 9. Not checked, and one remark on the files

- G. Pisier, CBMS 60 and Lecture Notes in Math. 1618: only previews of the first pages of Chapters 7-9 of the latter. J. Bourgain, Israel J. Math. 77 (1992) and 54 (1986): only the first two pages. S. V. Kislyakov, Zap. Nauchn. Sem. POMI 270 (2000) and his survey of 1999 on interpolation of H^p spaces: only the abstract or the title. K. R. Davidson, *Polynomially bounded operators, a survey* (1997): only the title. Any of these could contain a remark on the question.
- MathSciNet; the complete list of papers that cite [Bo84].
- Published versions against the preprints that were read ([GK01], [Kou90], [Pi92], [Pi97], [Pi12]). [Bo84] was read as OCR text, not as page images. The bibliographic data of [DP97], [GK01] and [Ki91] at the publishers.
- The source of the statement that mu occurs in a well known proof of Bernstein's inequality. The identity itself is checked.
- Theorem 1(ii) by direct computation with matrices (impossible, see Section 6).
- The PDF is consistent with the TeX file: I compiled the frozen copy, there were no warnings or overfull boxes, and the extracted text is identical to that of the PDF.

## 10. Comparison with the first audit

*To be written after the first verdict.*
