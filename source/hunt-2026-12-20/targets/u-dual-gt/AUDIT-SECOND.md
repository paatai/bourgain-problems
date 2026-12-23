# P032: second hostile audit of the paper on the dual of U

22 December 2026. The auditor is an AI agent. No human has checked the paper or this report.

**Final verdict: VALID for the new version** (sha256 45a40b3d…, 11 pages, Section 11). For the version with sha256 f6a33508…: VALID WITH MINOR FIXES, sources only (Section 10).

- **Version checked:** `papers/p032-uniformly-convergent-taylor-series-dual.tex`, 10 pages, sha256 `f6a33508367a1554b84e74ca04e11baf0406df77d1068d8d42e402ed93b2ee1e`; PDF sha256 `25e13b98e7e79661c4988127b4d59575f6538579ed15e11adc023a72b09e5680`. Frozen copies are in `audit-second/`. The hashes in `papers/` were the same at 16:19 UTC. The source compiles without warnings.
- **Independence:** Sections 1–8 were written before I opened any `AUDIT*`, `BLIND*`, `NOTE*`, `CONSTRUCTOR*`, `LOG*`, `CHANGES*` or `SHEET-TEXT*` file of this folder. What I knew about the first audit is only what the paper and the sheet say about it. I did use the notes of other AI agents on the literature in `lit/X2.md` and `lit/X4.md`.
- **Work files:** `audit-second/NOTES.md` (protocol), `audit-second/num/` (five scripts with output), `audit-second/refs/` (sources), `audit-second/check_fixes.py` (checks the wordings of Sections 6 and 7), `audit-second/check_new_version.py` (compares the new version with the old one).

## 1. First verdict

**VALID WITH MINOR FIXES.** The fixes concern only the account of the sources (Section 6). The mathematics needs no change.

- I read the paper three times and derived every step again. I found no error and no gap in Theorem 1, Corollaries 2 and 9, Lemmas 3 and 5–8, Proposition 4 and Remarks 10–12. All constants are right: norm of J at most 16, norm of Q at most 40, so C = 640.
- The theorem answers the question exactly as it stands in the source and on the sheet (Section 2).
- I found no published theorem that contradicts the result (Section 4).
- Required fixes: **F1**, the text [Bo84b], on which one claim of the paper rests, was read by the project only in OCR extracts of a scan, and the paper does not say so; **F2**, the original source of Bourgain's results on U* is not named.
- **A consequence that the paper does not state.** Theorem 1 also shows that two theorems of Bourgain about complemented subspaces of the disc algebra are false for U. If the extracts are right, this is the second of the two problems in [Bo84b], so both would be answered (Section 7, O1).

## 2. Does the theorem answer the question?

Yes. I read the source (Proc. ICM Warszawa 1983, Vol. 2).

- Page 945: "Let us say that X has the Grothendieck property (GP) provided B(X, l²) = Π₁(X, l²)."
- Page 947: U is the space of the functions f in the disc algebra that are the uniform limit of `D_n * f`, where D_n is the sum of the characters from 0 to n. The norm is the supremum over n of the supremum norms of `D_n * f`. This is the space and the norm of the paper.
- Page 948: "It is not known whether or not U* has the Grothendieck property. The results stated above indicate a restriction in extending the methods of disc algebra to the space U." The quotation in the paper is word for word right.

Corollary 2(ii) says that some operator from U* to l² is not 1-summing. This is the negation of (GP) in the sense of page 945. It is a full negative answer. The sheet states the same question with the same definition, and it separates this property correctly from the other "Grothendieck property" (weak* null sequences).

## 3. Line-by-line check

| Place | What I checked | Result |
|---|---|---|
| Section 1, definitions | U is a Banach space; p-summing; (GP); S_n f = 0 for n < 0, which (5.2) needs | right |
| (1.2), (1.3) and "The idea" | the two bounds; the factor 2C for complex values; `‖Φ_j‖_A ≥ X∫(abs Φ_j)²` | right |
| Comparison space (l¹-sum of the spaces l^∞_n) | it is a Schur space, so it is weakly sequentially complete and its reflexive subspaces have finite dimension; no finite cotype | right |
| (2.1), (2.2) | expansion of the Riesz product; the terms with one nonzero index are exactly the sum of θ_j Re g_j | right |
| Lemma 3 | even and odd number of nonzero coordinates | right |
| Proposition 4 | Gauss sums; the characters of (Z/3)^n make all means zero, also that of Φ_j²; gain p^(−1/2); constants 1 and 8 | right |
| Lemma 5 | integration by parts; 2 + 2/π = 2.64 < 3 | right |
| σ, (3.1) | values and derivatives agree at the points 1/4 + Z/2; abs σ' ≤ 1/4; Lipschitz constant 1 | right |
| Lemma 6(i) | two intervals, 3 + 3 = 6 | right |
| Lemma 6(ii) | Cauchy–Schwarz; the last inequality needs abs λ ≥ 25/14, and 4 is assumed | right |
| Lemma 6(iii) | principal value formula and its sign; π + 3.8 < 7; at most four intervals; 1 + 1/π + 19/(2π) = 4.342 < 5 | right |
| Table 1 | every parameter depends only on earlier ones | right |
| (4.1) | N ≥ 144; (√N/6)^B ≥ 4; n + 2 ≤ B/2 for n ≥ 2; 2304 < 10⁴ | right |
| (4.2), (4.3) | convolution with the Fejér kernel keeps all bounds; convergence in the A-norm; the limits are 1 and at least 1 | right |
| Lemma 7 | B factors; one factor is 1 by Lemma 3; `2^B (8nN)^((B−1)/2) ≤ (32n)^(B/2) N^((B−1)/2)` | right |
| Order of the frequencies | (2R−2)/(W−1) < 1 for W = 2nR ≥ 4R, so the map is increasing in the lexicographic order | right |
| Lemma 8(ii) | decomposition of an initial segment; 5(1 + 1/2 + 1/4 + …) + 1 ≤ 11 | right |
| Lemma 8(iii) | the frequency of the character is a nonzero multiple of S, all other frequencies are smaller than S; the same for Φ_j² because 2R ≤ nR | right |
| Lemma 8(i), (iv) | injectivity; the A-norm does not grow under the substitution | right |
| Kernel, (4.6) | V_L; ∫χH = 1/3; at most 4L consecutive frequencies; 1 + log(4L) ≤ 5X_L for all L ≥ 1 (L ≤ 13 from X_L ≥ 1, L ≥ 14 from the logarithmic bound) | right |
| (4.7) | X_(L+1) − X_L ≤ 4/π < 2, and the bound is at least 4, so L ≥ 1 and X_L is at least half of the bound | right |
| (4.8) | P_θ has mean 1; Riemann–Lebesgue; finitely many θ | right |
| Step 1 | blocks of length 4L − 1 at distance M ≥ 4L; 11 + 5 = 16 | right |
| Step 2 | spectrum of χH in (−3L, 3L); (1/3)(1/2)(9/10) = 3/20 | right |
| Step 3, (5.1)–(5.3) | difference of two partial sums at the point 1, for every integer r; sum of the coefficients 2^n; 2 + 1 = 3; real and imaginary parts give 6 | right |
| Conclusion | 6 · 20/3 = 40 | right |
| Corollary 2(i) | `J*Q*` is the identity; cotype inequality | right |
| Corollary 2(ii) | open mapping theorem; `v = FJ*`; functionals from the bidual are covered because `Σ abs x**(Q*e_l) = x**(Q*x) ≤ ‖Q‖` | right; no gluing of finite pieces and no weak* argument is needed |
| Corollary 2(iii) | the same argument with 2-summing norms | right |
| Corollary 9 | symmetrization f(t) + f(−t); condition r > L; the additional term in Λ'_i(f_j) is 0; constant 10 in place of 6 | right (constant about 1067) |
| Remarks 10–12 | place where the proof fails for the disc algebra; one point suffices; the open question on operators into l² | right |

## 4. Tests of consistency

Tests 1–6 are my own. Tests 7–14 compare with published theorems.

1. **Another derivation of the transfer.** Put `J₀g(t) = e(qt)χ(t)g(Mt)` and let `Q₀f` be the polynomial whose k-th coefficient is the coefficient of fH at the frequency q + kM. Then Q₀J₀ = id/3. By (5.2), `X_L` times each coefficient of `Q₀f` is at most twice the norm of f in U. Also `Q₀f(τ)` is a Riemann sum with the weights `H((τ+m)/M)/M`, so its supremum norm is at most twice that of f as soon as M ≥ 7L. Hence U contains uniformly complemented copies of the spaces of polynomials g whose norm is the maximum of three numbers: the supremum norm of g, the largest supremum norm of a partial sum of g, and X times the largest coefficient. Together with Proposition 4 this explains the theorem without the special choice (4.8) of M, and it gives the same three estimates.
2. **Another finite model.** I replaced the large prime and all 4^n vectors by p = 3 and b random vectors with entries ±1. For random signs the probability that a fixed combination of m ≥ 2 entries is 0 mod 3 is (1 + 2(−1/2)^m)/3 ≥ 1/4, so b of order n suffices. All A-norms are then known exactly. Complete enumeration gives ‖Q‖ ≤ 4.46 for n = 12, b = 72. The exact formula for the mean over all choices of the vectors gives a choice with ‖Q‖ ≤ 5.93 for n = 80, b = 370. In this model the Φ_j are independent and uniformly distributed on the cube roots of unity, so with the supremum norm alone the same Q has norm at least twice the mean of abs(Σ Re Φ_j), which is 10.11 for n = 80 and grows like √n. This confirms Proposition 4 with different functions, and it shows that the Fourier coefficients in the norm are what makes the difference.
3. **Vinogradov's inequality.** The Cauchy transform of the sum of θ_jΛ_j must be bounded in weak L¹. Its kernel is H times a function of size √n, and H has weak L¹ norm of order 1/X. So X ≥ c√n is necessary. The paper has a much larger X. The L¹ norm of the kernel is of order √n, but this is no obstruction, because the norm of U* is smaller than the L¹ norm.
4. **Averages over rotations.** Operators from U that commute with rotations are 2-summing into spaces of cotype 2 (the statement on the sheet; I derived it again). The average of the projection JQ over all rotations is a multiplier. Its coefficient at the frequency k is the sum over j of (coefficient of f_j at k)·Λ_j(e_k)/Λ_j(f_j), which is at most (20/3)nX^(−3). So the average is negligible, and the theorem does not contradict the statement on multipliers.
5. **Boundary case of the disc algebra.** If the partial sums are dropped, the best constant is at least c√n (cotype 2 of A*). The proof must then fail, and it does: for f = e(rt)χ(t) the left side of (5.2) divided by X is 1/3 and not O(1/X). So the proof uses the norm of U at the only place where it can.
6. **Joining the pieces.** Each operator T_n = (l¹_n → l²_n)∘Q_n is 1-summing with a constant that does not depend on n. If all of them could be joined to one 1-summing operator from the two-sided space into the l²-sum of the spaces l²_n, this would contradict the theorem of Lefèvre and Rodríguez-Piazza that such operators are compact, because T_nJ_n is the identity. The paper does not claim this, and the parameters depend on n. No contradiction.
7. **U\* is weakly sequentially complete** (Bourgain 1982, Saccone 1997). This excludes c₀ in U*, hence one infinite complemented l¹ in U. It does not exclude finite pieces. The construction cannot be made infinite: N depends on n.
8. **Property (V) of U, Dunford–Pettis property of U and U\*** (Bourgain, Saccone). The c₀-sum of the spaces l¹_n has both and contains them complemented. No contradiction.
9. **Reflexive subspaces of U\* embed in L^p** (source, p. 948). So U* cannot contain the l²-sum of the spaces l^∞_n. The construction does not give such a sum. The copies of l^∞_n have finite dimension, and Bourgain's statement has no uniform constant.
10. **Bounded sets in U\* that are not relatively weakly compact contain uniform copies of the l¹_n-basis** (Bourgain; Saccone, Proc. AMS 128 (2000), Theorem 2.1). The set of all Λ_j for all n is such a set. It does contain such copies: take one functional for each of k values of n with fast growing L; the kernels are then almost disjoint. No contradiction.
11. **U\* is a separable distortion of an L¹-space** (Saccone 1997, Theorem 4.1(e)). This means L¹ plus a separable space and gives no bound for the cotype.
12. **Results that need cotype 2 or (GP).** [Bo84] Corollaries 2.6, 2.7, 2.8, 2.11 and Theorem 5.1 hold for A and fail for U by Theorem 1. The introduction of [Bo84] says that the results "use heavily the fact that A is a log modular algebra". U is not an algebra (Saccone 2000, introduction).
13. **Lefèvre and Rodríguez-Piazza.** The Gordon–Lewis constants of the polynomials of degree N in U are at least c(log N)^(1/2). This is compatible with complemented copies of l¹_n. Since U and the two-sided space are not isomorphic, Corollary 9 needs its own proof, and it has one.
14. **Kislyakov.** The correction theorem with a logarithmic bound gives for the sum of θ_jΛ_j only the lower bound c√n/X, because half of the mass of H lies in an interval of length L^(−c), so that log(1/ε) must be of the order log L, that is, of the order X. His remark of 1995 that duals of spaces with the dual property "very often (counterexamples unknown)" have cotype 2 is not touched, since U does not have the dual property by (iii).

## 5. Numerical checks

One core, small sizes. The true parameters (N = (10⁴n)^B) are far too large for a computation, so the scripts test the lemmas and the identities, not the final numbers.

- `t1_lemmas.py`: supremum in Lemma 5 is 1.342 (paper: 3). For nine values of λ with abs λ from 4 to 8000: largest coefficient times √λ at most 2.03 (paper: 6), A-norm divided by √λ at most 0.91 (paper: 2), partial sums at most 1.38 (paper: 5). For L = 1, …, 1000: ∫χH = 0.33333, partial sums of χ at most 0.334 X_L (paper: 5), X_(L+1) − X_L ≤ 0.21 (paper: 2), and 1 + log(4L) ≤ 5X_L with a wide margin.
- `t2_model_norm.py`: exact dual norm of the sum of θ_j Re Φ_j in the finite model for n = 2, …, 10. It is never larger than the L¹ norm, and for X ≥ 81 it is clearly smaller: for X = 729 at most 0.93 against 1.18 (n = 4), 1.16 against 1.39 (n = 6), 1.46 against 1.78 (n = 8), 1.65 against 1.91 (n = 10). This is consistent but not decisive, because X is too small against 2^n.
- `t3_instance.py`: a complete instance in U for n = 2 with the vectors (1,1), (1,−1), N = 60, L = 9, M = 63, degree 1.55·10⁷. The means are 0 up to 3·10^(−18), the partial sums are at most 1.2 (paper: 11), Λ_i(f_j) = 0.102337 δ_ij, which is (1/6)∫(abs Φ_j)², and the formula of Step 1 agrees with direct sums up to 10^(−15). The A-norm is 22.0 for Φ_j and 5.7 for the mixed products.
- `t4_model_p3.py`: test 2 of Section 4.

## 6. Required fixes (sources only)

All old wordings occur exactly once in the frozen version. A changed copy compiles without warnings (11 pages; then the sheet has to say 11 pages).

**F1. How [Bo84b] was read.** The paper says that part (i) answers a question of [Bo84b], and that "two texts were not accessible to us in full". According to `lit/X2.md` (entry P119) the text of [Bo84b] itself was found only "in search extracts (OCR)", and `lit/X4.md` says "the problem text itself NOT obtained". I could not open it either: the publisher shows only pages 2–3 of the chapter. If somebody has read the full text in the meantime, only the page and the problem number have to be added.

- F1a. Old: `Lecture Notes in Math. \textbf{1043}, Springer, 1984, 5--7.`
  New: `Lecture Notes in Math. \textbf{1043}, Springer, 1984, 5--7. Read by us only in text extracts of a scan.` (Note after the comparison: write "of two scans".)
- F1b. Old: `We searched for an earlier answer and found none, but two texts were not accessible to us in full. One is \cite{LR07}.`
  New: `We searched for an earlier answer and found none, but three texts were not accessible to us in full. The first is \cite{Bo84b}, of which we read only extracts. The second is \cite{LR07}.`
- F1c. Old: `The other is the new edition of \cite{Bo84b} in the problem book of 1994 (Lecture Notes in Math.\ \textbf{1573}, Problem~1.2, p.~6), which may contain comments.`
  New: `The third is the new edition of \cite{Bo84b} in the problem book of 1994 (Lecture Notes in Math.\ \textbf{1573}, Problem~1.2, p.~6), which may contain comments. The editor of that chapter, Kislyakov, left out two problems of the edition of 1984 because they had been solved ``almost completely'' (p.~2), but he kept this one.`
  The last sentence is new evidence that the problem was open in 1994. I read it in the publisher's free preview (`refs/lnm1573_ch1_preview.pdf`).

**F2. The original source of Bourgain's results on U\*.** The paper cites only the congress report, which gives no proofs. Its reference [7] is the original.

- Old: `and by related ideas Bourgain showed that $U^*$ is weakly sequentially complete and that every reflexive subspace of $U^*$ embeds in some $L^p$ with $1<p<\infty$. He also proved that $U$ is not isomorphic to $A$ \cite[pp.~947--948]{Bo83}.`
  New: `and by related ideas Bourgain showed in a note of 1982 (C.~R. Acad.\ Sci.\ Paris S\'er.~I \textbf{295}, 623--625) that $U^*$ is weakly sequentially complete and that every reflexive subspace of $U^*$ embeds in some $L^p$ with $1<p<\infty$. He also proved that $U$ is not isomorphic to $A$. We quote these results from \cite[pp.~947--948]{Bo83}.`

## 7. Optional changes

**O1. A fourth part of Corollary 2 (recommended).** The copies of l¹_n are complemented n-dimensional subspaces E of U that are as badly complemented in C(K)-spaces as possible, and they contain l^∞_m only for bounded m. For the disc algebra Bourgain proved the opposite: E is complemented in every C(K) with a constant C log n ([Bo84], Corollary 2.6(ii)), and it contains l^∞_m with m ≥ δn ([Bo84], Theorem 5.1; I read both). According to the extracts in `lit/X2.md`, Problem 2 of [Bo84b] asks whether these two facts hold for U: "does an n-dimensional rho-complemented subspace E of U contain l^inf_m with m ~ n, and how well is it complemented in l^inf?" If this wording is right, Theorem 1 answers it in the negative, and then both problems of [Bo84b] are answered. The paper should mention Problem 2 only after somebody has seen the text. The mathematical statement does not depend on it. The proof below is mine and has been checked by nobody else. (Notes after the comparison: the statement was known in the project before, see Section 9. The distance "at most 2" in O1b is wrong, see Section 11.)

- O1a. After `\item[(iii)] There is an operator $U\to L^1(0,1)$ that is not $2$-summing.`:

```latex
\item[(iv)] There is an absolute constant $c>0$ such that for every $n$ there is a projection $P$ of $U$ onto an $n$-dimensional subspace $E$ with $\norm P\le C$ and the following properties. If $E$ is a subspace of a space $C(K)$, then every projection of $C(K)$ onto $E$ has norm at least $cn^{1/2}$. If $E$ has a subspace whose Banach--Mazur distance to $\ell^\infty_m$ is at most $2$, then $m\le c^{-1}$.
```

- O1b. After `but we give direct proofs.`:

```latex
Part (iv) shows that two theorems of Bourgain do not extend from $A$ to $U$: if $P$ is a projection of $A$ onto an $n$-dimensional subspace $E$, $n\ge2$, then $E$ is complemented in every space $C(K)\supset E$ by a projection of norm at most $C'\norm P\log n$ \cite[Corollary~2.6]{Bo84}, and $E$ has a subspace whose distance to $\ell^\infty_m$ is at most $2$, where $m\ge\delta n$ and $\delta>0$ depends only on $\norm P$ \cite[Theorem~5.1]{Bo84}.
```

- O1c. After `gives $n^{1/2}\le K\norm Q\norm J\le KC$ for all $n$, a contradiction.`:

```latex
(iv) Let $E=J(\ell^1_n)$ and $P=JQ$. Let $R$ be a projection of $C(K)\supset E$ onto $E$. Then $QRJ$ is the identity of $\ell^1_n$, and its $2$-summing norm is $n^{1/2}$. By Grothendieck's theorem the operator $QR\colon C(K)\to\ell^1_n$ satisfies $\pi_2(QR)\le K\norm{QR}$ with an absolute constant $K$. So $n^{1/2}\le K\norm Q\norm R\norm J\le KC\norm R$. If the distance of a subspace $F$ of $E$ to $\ell^\infty_m$ is at most $2$, then the distance of $Q(F)\subset\ell^1_n$ to $\ell^\infty_m$ is at most $2C$. Since $\ell^1$ has cotype~$2$, it follows as in the proof of (i) that $m^{1/2}\le K'C$ with an absolute constant $K'$.
```

  Theorem 5.1 of [Bo84] is stated for H^∞. It applies to a projection P of A onto E, because for r near 1 the operators f(z) → P(f(rz)) map H^∞ to E and are close to the identity on E.

**O2. Provenance.** Old: `Another AI agent, acting as a hostile auditor, derived every step of both versions again and found no error in the proofs.`
New: the same sentence, followed by `A second auditor, also an AI agent, checked every step of the final version without having seen the first report, tested the result against the known theorems on $U$ and with small numerical examples, and found no error either.` The sheet ("It passed a hostile audit by another AI agent.") can be changed in the same way.

**O3. The constant.** Old: `Our proof gives $\norm J\le16$ and $\norm Q\le40$, with explicit formulas for $J$ and $Q$.`
New: `Our proof gives $\norm J\le16$ and $\norm Q\le40$, so $C=640$, with explicit formulas for $J$ and $Q$.`

**O4. A simpler operator in the proof of Corollary 2(ii).** Old: `Let $F\colon\ell^\infty_n\to\ell^2_n$ be the operator $(Fx)_k=\frac1n\sum_{l=1}^nx_le(-kl/n)$. Then $\norm{Fx}_2=n^{-1/2}\norm x_2\le\norm x_\infty$, and $\norm{Fe_l}_2=n^{-1/2}$.`
New: `Let $F\colon\ell^\infty_n\to\ell^2_n$ be the operator $Fx=n^{-1/2}x$. Then $\norm{Fx}_2=n^{-1/2}\norm x_2\le\norm x_\infty$, and $\norm{Fe_l}_2=n^{-1/2}$.`

**O5. Sheet P119** (`problems/p119-structure-space-uniformly-convergent-fourier-ser/`), outside of my task. It says that the text of the problem is unknown and that P032 "is still open". Both statements are out of date: the sheet P032 quotes Problem 1.1 of the edition of 1984 and calls the question answered. By author and title P119 is the edition of 1994 of the same problem; nobody in the project has read the text of 1994.

## 8. Not checked

- **Not opened:** pages 5–7 of LNM 1043 and page 6 of LNM 1573 (only the publisher's previews, pages 2–3 and 1–2); the full text and the introduction of [LR07] (I read the abstract, the review in zbMATH, the list of references in Crossref, and Lefèvre's thesis of 2006, which describes the results and contains nothing on (GP) or on the cotype of U*); Bourgain's note of 1982 and his exposé 14 in the Séminaire d'Initiation à l'Analyse 1982/83; Oberlin's paper; Wojtaszczyk's book.
- **Statements read, proofs not checked:** [Bo84] Corollaries 2.6–2.8, 2.11, Theorem 5.1; [Ki91] Theorem 3.2.1, p. 57; [Vi76] Theorem II, p. 510; [Ki81] Theorem 2, p. 83; [Sa97], [Sa00]. The proof of the theorem uses none of them. The paper needs them only for the comparison with A and for the history.
- **History in the Provenance paragraph** (first version, constants 2592, 5376, 6560, hint of one line): not checked before the first verdict.
- **Novelty.** My own search (arXiv, Crossref, OpenAlex, web, 22 December 2026) found no earlier answer. The Bourbaki report on Bourgain's work of November 1983 (exposé 623, Théorème 1.17) and Kislyakov's papers of 1991, 1995 and 1999 do not mention one. This is no proof that there is none. All bibliographic data in the paper agree with Crossref or mathnet, except for [Bo84b], which I could not verify.
- No formal verification. No computation at the true size of the parameters.

## 9. Comparison with the first audit and the two reconstructions

Written after the first verdict. The state of this report at the first verdict (16:26 UTC) is kept in `audit-second/FIRST-VERDICT-frozen.md` (sha256 `3e366b26ae2c657cb4c3b0e0228499252766d95b3902ed4422ab82d6be1dd4ed`). After it I read `AUDIT-3.md`, `BLIND-3.md`, `BLIND-3B.md`, `CONSTRUCTOR-3-ADDENDUM.md`, `CHANGES-3.md`, `SHEET-TEXT-3.md`, `LOG.md`, `AUDIT.md`, Section 6 of `NOTE.md`, and from `CONSTRUCTOR-3.md` only the last two sections. Sections 1–8 above were not changed, except for one note at F1a and one at O1.

**Where both audits agree**

- Both derived every step again and found no error and no gap. All constants that occur in both reports are the same: 2 + 2/π in Lemma 5, 25/14 and 4.34 in Lemma 6, 11 in Lemma 8, 5X_L in (4.6), 16 in Step 1, 3/20 in Step 2, 3 and 6 in Step 3, then 40 and 640, and less than 67 for the norm of Q in Corollary 9.
- Both say that Corollary 2(ii) answers the question exactly as it stands. Both found no contradiction with a published theorem.
- The wording fixes P1–P12 of the first audit are in the version that I checked, except P7 and P10. P7 became superfluous with the new proof, and P10 was optional. My version differs from the last version that the first auditor checked (sha256 `960dd3b0…`) in four places, none of them mathematical (I compared the two files).

**What the first audit did not ask for**

1. F1. `AUDIT-3.md` (7.2 and Section 11), `AUDIT.md`, `CONSTRUCTOR-2.md` and `CONSTRUCTOR-3.md` (Section 8) all say that the text of 1984 is known only from text extracts of two scans. The paper does not say it, and the first audit did not list this as a fix. In F1a "of a scan" should read "of two scans". I have now read the extracts. They support the sentence in the paper: one scan has "Does {J * have any cotype ^ < 00 ? Is (J of cotype 2?", so the star after U is visible in the first question.
2. F1c. The first auditor knew the editor's remark of 1994 (7.2, no. 3), but it did not get into the paper. One more piece of evidence: the index of the problem book of 1994 lists "cotype" for Problem 1.2 (`audit3/refs/ia_fts_1574.txt`) and "Grothendieck theorem" only for Problems 1.9 and 7.2 (`audit-second/refs/ia_index_lnm1574.txt`).
3. F2. The first audit lists Bourgain's note of 1982 among the texts that could not be read. It did not ask for the reference in the paper.

**What I did not know at the first verdict**

1. **O1 is not new in the project.** `CONSTRUCTOR-3-ADDENDUM.md`, Corollary 3(b) and (c), contains the same statements, with explicit constants: if E contains a λ-isomorphic copy of l^∞_m, then m ≤ 8C²λ²; every factorization of the identity of E through l^∞ has norm at least √n/(K_G C). The first auditor checked them (`AUDIT-3.md`, Section 11: correct). They were left out of the paper by a decision of 13:56 UTC. I found them again without knowing this, and the proofs are the same. So the Provenance must not name the second auditor as the source of the new part.
2. Test 1 of Section 4 is close to `NOTE.md`, 6.2, and to Lemmas 1 and 2 of `BLIND-3B.md`.
3. The simpler operator of O4 is used in both reconstructions.
4. The publisher shows pp. 11–12 of [LR07], and these pages contain the whole introduction (`audit3/refs/prev_s00208-006-0064-0.pdf`). I read them. They mention neither (GP) nor cotype, so the sentence in the paper is right. This corrects the entry on [LR07] in Section 8.
5. The first audit has two tests that I did not have. (a) An exact linear program for a finite model over the field with two elements: for n = 3 the norm of the sum falls to 1.001 while the L¹ norm stays at 1.5. (b) Operators T from the polynomials of degree at most D, with the norm of U, to a space of cotype 2 satisfy π₂(T) ≤ C(log D)^(1/2)‖T‖. So the theorem needs n ≤ C log D, and the degrees in the paper are far larger. Only this report has the model with random vectors and growing n (test 2), the necessary size of X that follows from Vinogradov's inequality (test 3), the average over all rotations (test 4), and the comparison with the separable distortion of an L¹-space and with Kislyakov's correction theorem (tests 11 and 14).

**The two reconstructions**

I read both proofs completely and recomputed their constants (`audit-second/num/t5_reconstructions.py`). Both are complete, and I found no error. The constants 168 · 32 = 5376 and 82 · 80 = 6560 are right. Both use the idea of the paper, so they are not independent methods. They do confirm the two estimates with other functions: `BLIND-3.md` uses D_LΦ_j itself and then inverts a matrix that is close to the identity; `BLIND-3B.md` uses one-sided blocks of coefficients in place of D_L, and a partial sum of the sawtooth series in place of χ.

**The Provenance paragraph**

Its statements agree with the files: 36 · 72 = 2592 for the version with a window; the constants 5376 and 6560; the content of the hint; the remark on the disc algebra for the agent without a hint; V and σ from `BLIND-3.md` (σ is half of the function ψ there); "without being told whether they are true" (the task text says "it may be true or false; find out which"). The hint contains the plan of the proof. The paper reports its content, so nothing is hidden.

**A limit of all these checks**

According to their headers both reconstructions were written by the same AI model (Claude Opus 5.6), and this audit was made by the same model. Such agents can share a blind spot. Their agreement is weaker evidence than the agreement of independent people.

**One more optional change on the sheet P032 (O6).** The line under "Most recent source confirming openness" is right for (GP), but it leaves out the problem book of 1994.
Old: `no explicit statement after 1990 was found.`
New: `for the Grothendieck property of \(U^*\) no explicit statement after 1990 was found. Bourgain's problem on the structure of \(U\) is again in the problem book of 1994 (Lecture Notes in Math. 1573, Problem 1.2, p.~6), and its index lists the word ``cotype'' for this problem. We have not read the text.`

## 10. Final verdict for the version of 15:08 UTC (sha256 f6a33508…)

**VALID WITH MINOR FIXES.** The mathematics is valid as it stands: Theorem 1 with C = 640, Proposition 4, Corollary 2(i)–(iii), Corollary 9 and Remarks 10–12. Corollary 2(ii) is a complete negative answer to the question on the sheet. The required fixes are F1 (with "two scans") and F2; both concern sources only. The comparison with the first audit gave no reason to change the first verdict.

## 11. The new version (version 5, 11 pages)

tex: sha256 `45a40b3de5a72852673aaf4c10c216756bc930f689504f803d87e0fb8b9f5e24`; PDF: sha256 `094d35453a03f0182d684603cbd12d232d4134d98482ad7f6e0a8f637fea275e`. Copies: `audit-second/paper-frozen-2.tex` and `.pdf`.

I compared this version word by word with the version of 15:08 UTC. The list in `CHANGES-PAPER-2.md` is complete: its twelve changes, applied to the old file, give the new file exactly. "The idea", Sections 2 to 5 with the whole proof of Theorem 1, and Section 7 are unchanged. F1 (with "two scans"), F2, O2, O3 and O4 are entered correctly. I checked the statement and the proof of the new part (iv) of Corollary 2 step by step: both are correct, with c = min(1/(KC), 1/(K'C)²). Its proof uses only J and Q, so Corollary 9 and Remark 11 are right for it too. The new paragraph on the disc algebra is right, and so is the short argument that carries Theorem 5.1 from H^∞ to A. The Provenance gives the origin of (iv) correctly. I compiled the file: 11 pages, no warning except one underfull line in the reference [Sa97]. The text of my PDF and of the PDF in `papers/` is the same. I also read `SHEET-TEXT-4.md`; its texts agree with the paper.

**A correction to my own text.** O1b said that the distance in Theorem 5.1 of [Bo84] is at most 2. This is wrong. I had read only the text layer of the scan, which prints the letter λ as "2". The page image (p. 40) has d(F, l^∞_m) ≤ λ with λ = λ(M). The writer found this. His wording is right, and part (iv) is now stated for every λ. This is needed for the sentence that Theorem 5.1 does not extend to U. I have now also read Corollaries 2.6 and 2.7 on the page image (p. 20); they are quoted correctly.

**One optional change (O7), abstract.** The new clause speaks of all complemented subspaces, but (iv) and the two theorems of Bourgain are only about those of finite dimension.
Old: `and so is the structure of complemented subspaces.`
New: `and so are finite-dimensional complemented subspaces.`
With this wording Theorem 1 stays on page 1 (tested; with a longer clause it moves to page 2).

**Final verdict for this version: VALID.** No required fix is open. The limits in Sections 8 and 9 remain: [Bo84b] was read only in extracts; the edition of 1994, pp. 13–31 of [LR07] and Bourgain's note of 1982 were not read; and no human has checked the paper or this report.
