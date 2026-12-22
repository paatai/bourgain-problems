# P302: hostile audit of the paper (22 December 2026)

Referee: an AI worker (this report is AI-generated; no human has checked it). It checks the paper, not the older file `CONSTRUCTOR.md`.

**Version read.** `papers/p302-propagator-rough-potentials-tori`, written 22 December 2026, 10:04:13 UTC, 10 pages.

- `.tex` sha256 `c885cbb0f62c9718ff7538b20d01b33a45d496ab5d28b344ffc7cc7f48f849e7`
- `.pdf` sha256 `3946b8ec4192cdc9c88fa5b9a77d4e1e4abbe8b615854ff64512b84f145556c3`

The text of the PDF is identical to a fresh compilation of the TeX file (no warning about references, no overfull box). Numbers below are those of the PDF: Theorems 1-4, Corollary 5, Lemma 6 (form sums), Proposition 7 (criterion), Lemma 8 (average), Lemma 9 (peak), Lemma 10 (cone sum), Lemma 11 (window).

## 1. Verdict

**VALID WITH MINOR FIXES.** I read every proof line by line, twice. I found no gap and no error in any proof. All statements agree with what is proved, with the public sentence in Section 7 of `AUDIT.md`, and with the problem sheet. All quotations agree with the sources.

The three required fixes are about sentences, not about proofs. Two of them concern the Provenance paragraph and the abstract, which describe the audited text and not the present one.

## 2. Required fixes, with exact replacement texts

All replacement texts of Sections 2 and 3 were inserted together into a scratch copy, which compiles without warnings (11 pages).

**R1 (Provenance).** The paragraph says that the proof passed an audit and a blind reconstruction and that the audit did not change the proofs. The proofs in the paper are not the audited ones at five places (Section 5 below), and a reader cannot see this. Also, "with the same arithmetic" is no longer true: for d = 3 problem P291 uses the class 0 mod p^2, the paper uses -1 mod p.

Old:

```latex
It passed a hostile audit and a blind reconstruction by independent AI workers (the part on $W^{s,r}$ passed the audit only). In the blind reconstruction only the statements of Theorems~\ref{thm:nec}, \ref{thm:suff} and~\ref{thm:arith} were given. Theorem~\ref{thm:smooth} and the deduction of Corollary~\ref{cor:answer} were checked by the audit only. The audit changed the statements about scope and credit, but not the proofs.
```

New:

```latex
A first version passed a hostile audit and a blind reconstruction by independent AI workers. In the blind reconstruction only the statements of Theorems~\ref{thm:nec}, \ref{thm:suff} and~\ref{thm:arith} were given; Theorem~\ref{thm:smooth} and the deduction of Corollary~\ref{cor:answer} were checked by the audit only. This audit changed the statements about scope and credit, but not the proofs. After it some proofs were changed: Lemma~\ref{lem:forms} and, for $d=3$ in Theorem~\ref{thm:arith}(b), the residue class $-1$ modulo $p$ were taken from the blind reconstruction; in Theorem~\ref{thm:arith}(b) the case $d=4$ is now treated together with the other even $d$; the common steps of Theorems~\ref{thm:suff} and~\ref{thm:smooth} are stated once, as Proposition~\ref{prop:criterion}; and the last step in the proof of Theorem~\ref{thm:smooth} is new. The new text was checked line by line in a second hostile audit by an AI worker, which led to changes of wording only.
```

Old:

```latex
with the same arithmetic and a different analytic argument.
```

New:

```latex
with similar arithmetic (for $d=3$ with the residue class $0$ modulo $p^2$ in place of $-1$ modulo $p$) and a different analytic argument.
```

**R2 (abstract, last two sentences).** Same reason.

Old:

```latex
The proofs were generated using Grok Bot using Grok Build, audited by a second AI agent and, except for the result on $W^{s,r}$, reconstructed blind. They are unrefereed and have not been checked by a human.
```

New:

```latex
The proofs were generated using Grok Bot using Grok Build and audited by other AI agents; an earlier version of them was, except for the result on $W^{s,r}$, also reconstructed blind. They are unrefereed and have not been checked by a human.
```

**R3 (Section 1.5, the exponent p = p_0).** For d = 2 the sentence does not fit Section 1.4. If the preprint [ZZ26] is correct, then `K_p(2)` is finite exactly for p > 1, and Theorem 2 with a smaller p_0 covers all these p. So for d = 2 the question is not simply open.

Old:

```latex
for $d\ge2$ we do not know whether $K_p(d)<\infty$ implies that $V\mapsto U_V$ is Lipschitz on bounded subsets of $L^p(\T^d)$ with the same $p$.
```

New:

```latex
for $d\ge2$ we do not know whether $K_p(d)<\infty$ alone implies that $V\mapsto U_V$ is Lipschitz on bounded subsets of $L^p(\T^d)$ with the same $p$. (If \eqref{eq:conj} holds on $\T^d$ and $p>d/2$, then the answer is yes, because Theorem~\ref{thm:suff} can be applied with a smaller $p_0$. So for $d=2$ the question is settled if the result of \cite{ZZ26} is correct.)
```

## 3. Recommended changes (not a condition)

**S1 (the endpoint exponent; my answer to part (iii) of the extra question, see Section 8).** Section 1.4, paragraph on Theorem 3, directly after "In Section 5 we give complete proofs for d = 3 and for all even d >= 4." add:

```latex
The exponent $q=2d/(d-2)$ is not part of \eqref{eq:conj}. Bourgain and Demeter \cite[Conjecture~2.6]{BD15} include it in the conjecture for larger $q$, with an additional factor $E^\eps$. By Theorem~\ref{thm:arith}(b) an unbounded factor is necessary at this exponent if $d=3$ or if $d\ge4$ is even. So formulations without such a factor, for example \cite[Conjecture~1.1]{Pe26} for $d\ge5$, should be read with the exponent $2d/(d-2)$ excluded, at least for even $d$.
```

and in the bibliography, after [Ke13]:

```latex
\bibitem[Pe26]{Pe26} D.~Pezzi, \emph{Sharp eigenfunction bounds on the torus for large $p$}, arXiv:2603.10927v2, 6 April 2026. Preprint, not refereed.
```

**S2 (last limit of Theorem 4).** The step is correct, but no reason is given for the bound by R.

Old:

```latex
let $\rho_\eps\ge0$ be a smooth approximate identity on $\T^d$. The functions $\rho_\eps*V_i$ are smooth, their norms in $W^{s,r}$ are at most $R$, and $\rho_\eps*V_i\to V_i$ in $W^{s,r}$ as $\eps\to0$.
```

New:

```latex
let $\rho_\eps\ge0$ be a smooth approximate identity on $\T^d$ with $\int\rho_\eps\,d\mu=1$. The norm \eqref{eq:sobolev} does not change if $V$ is translated, and since $r<\infty$, translations are continuous in this norm. So by Minkowski's inequality the smooth functions $\rho_\eps*V_i$ have norm at most $R$ in $W^{s,r}$, we have $\|\rho_\eps*(V_1-V_2)\|_{s,r}\le\|V_1-V_2\|_{s,r}$, and $\rho_\eps*V_i\to V_i$ in $W^{s,r}$ as $\eps\to0$.
```

**S3 (Lemma 9).** The quotient is 0/0 if no lattice point lies on the sphere. Replace `For $2\le q\le\infty$ we have` by `If $r_d(\lambda)>0$ and $2\le q\le\infty$, then`. (The lemma is used only for such lambda.)

**S4 (after Corollary 5).** T is not introduced. Replace `By (ii), for every $\eps>0$ every nonempty open subset` by `By (ii), for all $T,\eps>0$ every nonempty open subset`.

**S5 (origin of the conjecture, optional).** [BD15, Section 2.3] and [BGSZ26, Section 2.2] trace the conjecture back to J. Bourgain, *Eigenfunction bounds for the Laplacian on the n-torus*, Internat. Math. Res. Notices 1993, no. 3, 61-66. The paper cites only [Bo13, (0.7)]. I could not open the 1993 paper, so a mention would have to be "according to [BD15]".

## 4. Line-by-line check

| Place | Result | What was checked |
|---|---|---|
| Section 1.2 | OK | q < 2d/(d-2) if and only if p > d/2 for q = 2p'; `K_p` does not increase in p; `K_p^2` is the best constant in the dual inequality, also for p = 1 and p = infinity |
| Section 1.3, range of p in Theorem 2 | OK | p > p_0 always gives p > max(1, d/2), so the form sum exists; `K_1(1)` = 2^(1/2) |
| Corollary 5 (i) | OK | [A] => [B] with p_0 between d/2 and p (p_0 >= 1 because d >= 2), p = infinity by (2.1); [B] => [C]; [C] => [A] is the contrapositive of Theorem 1. The fixed T causes no loss, because Theorem 1 gives the jump for every T |
| Corollary 5 (ii) and the text after it | OK | d = 2 from Theorem 3(c), d = 3 and even d >= 4 from (b); density of bounded functions in L^(d/2) gives discontinuity at every point |
| (2.1) | OK | sign and order of the factors |
| Lemma 6 | OK | see Section 5, item 3 |
| Theorem 1, Step 1 | OK | duality with smooth W >= 0, also for p = 1; h is an eigenvector of `P_E W P_E` in a space of finite dimension |
| Theorem 1, Step 2 | OK | b is orthogonal to the eigenspace, the gap is 1 because the eigenvalues are integers; sign in Duhamel; the integration by parts gives 2 + cat; (3.1) follows from a <= sup W |
| Theorem 1, Steps 3, 4 | OK | `H_0 S = m^2 S H_0`; c <= 2 pi/n, c a t_n = pi; the background V_0 costs 2 t_n sup abs(V_0); t_n -> 0 gives every T |
| Proposition 7 | OK | see Section 5, item 4 |
| Section 4.2 | OK | `I_j` has at most 3 * 2^j * abs(y) elements, abs(E - z) >= 2^(j-1) abs(y); bounds 6K^2 and 2/(2^j abs(y)); Riesz-Thorin with 1/q = (1-theta)/q_0 + theta/2; sum over j; both Hoelder exponents |
| Section 4.3 | OK | truncation keeps the bound R; no circle: Theorem 3(a) is proved without Section 4; lower semicontinuity of the norm under strong limits |
| Lemma 8 | OK | at most Y/Q + 1 values; lambda <= Y is enough because d/2 - 1 > 0; lambda -> infinity because d >= 3 |
| Lemma 9 | OK | cos 1 = 0.540 > 1/2; needs r_d(lambda) > 0 (S3) |
| Theorem 3 (a), (c) | OK | exponent d/(4p) - 1/2; r_2(5^j) = 4(j+1) |
| (5.2), Theorem 3 (b), d = 3 | OK | see Section 5, item 1 |
| Lemma 10, (5.3), (5.4), Theorem 3 (b), even d | OK | see Section 5, item 2 |
| Section 6, reduction to r = (d+2)/2 | OK | Hoelder with the kernel abs(x-y)^(-g), g < d because s' < s |
| Lemma 11, Step 1 | OK | the cut-off is at least cos(1/2) on the needed range; (6.1) uses W >= 0 |
| Lemma 11, Step 2 | OK | W - zeta_N * W is bounded by C N^(-s); W_0 is a constant; `W_j` has frequencies in (-N, N)^d |
| Lemma 11, Step 3 | OK | 3^d neighbours; Hoelder in x, then in t with exponent theta = 1 - 2/q; Galilean formula; [BD15, Theorem 2.4] at its smallest exponent gives N^eps; eps = s/4 leaves 2^(-js/2) |
| Theorem 4, end | OK | two sets of consecutive integers per window; 1 - theta > 0 also for d = 1; last limit: Section 5, item 5 |

## 5. The places that the author changed after the first audit

1. **Theorem 3(b), d = 3, class -1 mod p: OK.** The number of k in F_p^3 with |k|^2 = -1 is p^2 + (g_p)^4/p = p^2 + p for every odd prime, because (g_p)^2 = (-1/p) p. So N/Q^2 is the product of the factors 1 + 1/p, Lemma 8 applies with b = -1, and Lemma 9 with q = 6 gives the claim. No step needs lambda to avoid the numbers 4^a(8b+7); Lemma 8 chooses a lambda with many points. I counted p = 3, ..., 23 by computer: exact agreement.
2. **Theorem 3(b), d = 4 together with even d >= 6: OK.** The places where small d matters: (5.3) at d = 4, p = 5 reads 19 >= 12.5, true; `p^(d-1) <= |S_p| <= 2p^(d-1)` holds for d >= 2; q = 4, q' = 4/3, (d/2+1)q' = 4 = d; Lemma 8 needs d >= 3; the sentence r_d(lambda) <= C lambda^(d/2-1) is used for d >= 6 only and only as motivation. The points 2 pi l/p are different and at least 2 pi/y^2 apart, the supports have radius less than 1/(2y^2). All terms in the lower bound for the integral of f_lambda G are positive. The result is a factor D^((d-2)/(2d)), for d = 4 it is D^(1/4). Lemma 10 and (5.3) were also checked by direct summation for (d,p) = (4,5), (4,13), (6,5). The remark in Section 1.5 on odd d (the cone sums vanish) is correct as well.
3. **Lemma 6 (form sum, strong convergence): OK.** Sobolev needs alpha >= d/(2p), and alpha > 1/2 if p = 1, d = 1; both hold. `(E+1)^a <= c^(a-1)(E+c)` holds for c >= 1. The resolvent formula follows by comparing forms on H^1. One c serves all V^(k), so the convergence is in the norm resolvent sense, and this gives strong convergence of the groups. The case p = d/2, d >= 3 with alpha = 1 is also correct.
4. **Proposition 7: OK.** With Lambda as defined, `C_1 Lambda^(-theta) R <= 1/2`, the Neumann factor is at most 2, and the sum is at most 2C_1. The identity for Phi Phi* and the Fourier transform -iA(H - lambda - i Lambda)^(-1)A are correct; the factor exp(2 Lambda T) comes from removing the weight on (0,T). The proposition uses X only through (4.1), through linearity (V_1 - V_2 is in X) and through boundedness of the functions, so it can serve both theorems. In Section 4.2 the space is all bounded functions with the L^p norm, in Section 6 all bounded functions in W^{s,r}; (4.1) is verified in both cases for F_1, F_2 of any sign.
5. **Theorem 4, last limit (seen by nobody but the author before): OK.** The map from V to the pair V(x), (V(x)-V(y))/|x-y|^(d/r+s) is an isometry into an L^r space, and translations act on it. So the norm (1.4) is invariant under translations, and they are strongly continuous for r < infinity. For rho >= 0 with integral 1, Minkowski's inequality gives the constant 1. This holds for V_1, V_2 and also for V_1 - V_2, so the inequality for the smooth functions has the right-hand side C times the norm of V_1 - V_2 with C = C(R). Lemma 6 with exponent r > max(1, d/2) gives strong convergence of the groups. The sign condition on rho is needed for the constant 1; a signed kernel would only give a larger R, as in the older version. Only the reason is missing in the text (S2).

## 6. Comparison with the sheet and with the public sentence

| Statement | Public sentence (`AUDIT.md`, Section 7) | Sheet, "Our progress" | Paper |
|---|---|---|---|
| equivalence with (0.7) of arXiv:1107.1129, d >= 2, standard torus | yes | (a) | Corollary 5 (i) |
| jump 2 at p = d/2 for d = 3, even d >= 4, and p = 1, d = 2 | yes | (b) | Corollary 5 (ii) |
| W^{s,r}, 0 < s < 1, (d+2)/2 <= r < infinity | second sentence | (c) | Theorem 4 |
| odd d >= 5 open at p = d/2 | yes | yes | abstract, Section 1.5 |
| p < d/2 is due to Kerdelhue | yes | yes | abstract, Sections 1.3, 1.4 |
| d = 2, p > 1 depends on an unrefereed preprint | yes | yes | Section 1.4 |
| d >= 3: a reduction, not an answer; no finite p_0 known | yes | yes | abstract, Section 1.3 |
| other flat tori and other manifolds not covered | yes | yes | Sections 1.1, 1.5 |

They agree. The fixes M1-M6 of the first audit are carried out. The forbidden wordings ("solved", "solved on tori", "fails at the critical exponent" without the dimensions) do not occur.

Two remarks on the sheet, not on the paper. (1) "Parts (a) and (b) passed both the hostile audit and the blind reconstruction" is slightly too strong: Theorems 1-3 were reconstructed, the short deduction of (a) from them was only audited (see the header of `BLIND.md`). (2) If the paper is published, the sheet should name it; its last sentence "No paper was written" refers to the sphere result only.

## 7. Credit and quotations

| Citation in the paper | Read at | Result |
|---|---|---|
| [BBZ13] Prop. 2.8, Remark on p. 1607 | published PDF (JEMS 15, 1597-1628) | quotation is verbatim, including "[5, Theorem 2]" and "p < infinity"; [5] is Burq, Gerard, Tzvetkov, Math. Res. Lett. 9 (2002); tori are R^2/AZ x BZ; the resolvent bound is for distance at least 1 from the real axis |
| [Ke13] Theorem 2.1, Section 3.1, Remark 2.3, Theorem 4.1 | arXiv v1 (only version) | correct; "the problem is open for d >= 3" is verbatim; no journal version found |
| [Bo13] (0.5), (0.7), (3.10), sentence after (3.10) | arXiv v1 | correct, quotation verbatim; the remark that for n = 4 the quotient in (3.10) is unbounded is true (r_4(R^2) = 8 sigma(R^2) for odd R) |
| [BGSZ26] Section 2.2 (4), (5), Theorem 3.3, (5.2), Prop. 5.3, Remark 5.4, Theorem 8.1 | published version, Forum Math. Sigma 14 (2026), e47 | correct; in the published Theorem 3.3 the case d = 4 has a misprint (lambda in place of lambda^2), which does not matter here |
| [BD15] Theorem 2.4 | arXiv v3 | correct; the interval and the constants fit the use in Lemma 11 |
| [XZ26] Theorem 1.2 | arXiv v2 (latest) | correct: constants for every q < 6, d = 2 |
| [ZZ26] Theorem A, AI statement, Lean statement | arXiv v1 (latest) | correct |

"We found no earlier source" and "for even d >= 6 we found no proof in the literature": my own searches (arXiv and web, 22 December 2026, on toral eigenfunctions, discrete restriction on spheres, and the dependence of the propagator on the potential) found nothing against these sentences. New hits without relevance to the claims: arXiv:2606.08650, 2608.19531, and a McGill thesis of 2012 (Tousignant-Barnes, Theorem 20) that proves unboundedness only for q > 2d/(d-2), d >= 5.

## 8. Extra question: Conjecture 1.1 of arXiv:2603.10927 (Pezzi)

Text in version 2 (6 April 2026, the latest; TeX source read):

> Let p >= 2 and d >= 2. Let T^d be the square torus. Suppose e_N is an eigenfunction of sqrt(-Delta). Let eps > 0. Then ||e_N||_p <~_eps N^eps (N^{(d-2)/2 - d/p} + 1) ||e_N||_2. The extra C_eps N^eps factor can be omitted if d >= 5.

Version 1 has the same content. Constants may depend on d and p, never on N (its Notation section).

**(i) Literally, yes, but only at one exponent.** For p = 2d/(d-2) the power of N is N^0. So for d >= 5 the last sentence claims a uniform bound at this exponent, and for even d >= 6 Theorem 3(b) says that there is none. If N must be an integer, the contradiction remains: for d >= 5 every lambda >= 1 satisfies r_d(lambda) >= c_d lambda^(d/2-1) ([BGSZ26, Theorem 3.3]), so in the proof of Theorem 3(b) one can take lambda = (Qm)^2 with large m. There is no contradiction for d = 2, 3, 4 (there the factor stays), for odd d >= 5 (Theorem 3 says nothing), or for any other p. The theorems of that preprint need p > 2d/(d-4), or p > 2d/(d-3) with a logarithm (p > 6 for d = 5), and are not affected.

**(ii) It looks like a slip: a missing condition on p.** The critical exponent p = 2d/(d-2) should be excluded from the last sentence, or the factor should stay there. It is not a missing epsilon in the displayed formula, and not a missing condition on a spectral window (the statement is about exact eigenfunctions). Reasons:

- The only reason given for dropping the factor is that the number of lattice points on the sphere has no N^eps for d >= 5. This explains the peak at the origin and says nothing about the exponent where the contributions of all rational points add up.
- The text says that the two terms "balance at p = 2d/(d-2)" and then speaks only of p > 2d/(d-2) and p < 2d/(d-2).
- Bourgain's versions without a factor, (0.7) and (0.8) in arXiv:1107.1129, exclude the exponent. The version of Bourgain and Demeter that includes it (arXiv:1403.5335v3, Conjecture 2.6; also arXiv:1205.2414, Conjecture 1.1) has N^eps.

What the author had in mind cannot be read off the text. So the paper should not speak of an error and should not say that a conjecture is disproved.

The same wording without a factor and with the exponent included occurs elsewhere: Germain and Rydin Myerson, arXiv:2207.02967v2, where Bourgain's conjecture is quoted for p >= 2d/(d-2); arXiv:2104.13274, conjecture (1.4); Germain's survey arXiv:2306.16981, (3.4). So a remark should not single out one author as wrong.

**(iii) Yes, one neutral passage is useful:** the text S1 in Section 3. Without it a reader who knows arXiv:2603.10927 will see a contradiction and will not know which side is meant. S1 states the fact, cites the published form with the factor E^eps, and says how the other form should be read. Not acceptable: "disproves Conjecture 1.1", "disproves the discrete restriction conjecture", "contradicts Bourgain's conjecture".

## 9. Limits of this audit

- Not opened: J. Bourgain, Internat. Math. Res. Notices 1993, no. 3, 61-66 (known to me only through [BD15], [BGSZ26] and arXiv:1205.2414).
- The proofs of the cited theorems were not checked: [Ke13], [BGSZ26], [BD15], [XZ26], [ZZ26]. Only [BD15, Theorem 2.4] is used in a proof of the paper (Theorem 4). [Ke13] is used for the remark on other flat tori, [BGSZ26, Theorem 3.3] only as motivation.
- Small computations: `audit-paper/checks.py`, output `audit-paper/checks.txt` (counts for item 1, cone sums for item 2, r_d(n)/n^(d/2-1) for d = 4, 5, 6, 8, and a discrete check of the mollifier inequality). They support the proofs and replace none.
