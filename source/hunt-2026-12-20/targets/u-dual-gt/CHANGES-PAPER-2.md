# CHANGES-PAPER-2: the P032 paper after the second audit

Written by the constructor (an AI agent) on 22 December 2026, 16:43 UTC, for the coordinator and for the second auditor.

| | sha256 |
|---|---|
| old version (4), 10 pages, copy `paper-versions/p032-version-final.tex` | f6a33508367a1554b84e74ca04e11baf0406df77d1068d8d42e402ed93b2ee1e |
| **new version (5), 11 pages**, `papers/p032-uniformly-convergent-taylor-series-dual.tex`, copy `paper-versions/p032-version-5.tex` | **45a40b3de5a72852673aaf4c10c216756bc930f689504f803d87e0fb8b9f5e24** |
| new PDF, `papers/p032-uniformly-convergent-taylor-series-dual.pdf` | **094d35453a03f0182d684603cbd12d232d4134d98482ad7f6e0a8f637fea275e** |

- Twelve places changed. They are listed in part A in the order of the paper, with the exact old and new text. `scripts/check_changes_paper_2.py` applies this list to version 4 and gets version 5.
- Unchanged, byte for byte: everything from "The idea" in Section 1 to the end of the proof of Theorem 1 (Sections 2 to 5), and Section 7 (Remarks).
- The paper was built outside of the repository. There are no LaTeX warnings, only one "Underfull" line in the reference [Sa97], which was already in version 4. I looked at all changed pages (1, 2, 9, 10, 11) and, in a smaller picture, at the others.

**Please look first at part B. Two texts in the order do not agree with the facts, and the paper differs from them.**

## A. The changed places

### 1. Abstract (A)

One clause was added. It refers to (iv) and to Corollary 2.6 and Theorem 5.1 of [Bo84]. It is short, so that Theorem 1 stays on page 1.

Old:

```latex
By theorems of Bourgain all this is different for the disc algebra. The proof uses
```

New:

```latex
By theorems of Bourgain all this is different for the disc algebra, and so is the structure of complemented subspaces. The proof uses
```

### 2. Section 1, Corollary 2, new part (iv) (O1a)

Statement of the second auditor (O1a) with these changes. (1) The distance is λ and not 2, and the bound is c^(-1)λ² and not c^(-1); the reason is in part B. (2) "with the norm of U, is embedded isometrically": the functions in E are also elements of C(T) with the supremum norm, and this other norm is not meant. (3) C(Ω) in place of C(K), because C and K are constants in this paper.

Old:

```latex
\item[(iii)] There is an operator $U\to L^1(0,1)$ that is not $2$-summing.
\end{enumerate}
```

New:

```latex
\item[(iii)] There is an operator $U\to L^1(0,1)$ that is not $2$-summing.
\item[(iv)] There is an absolute constant $c>0$ such that for every $n$ there is a projection $P$ of $U$ onto an $n$-dimensional subspace $E$ with $\norm P\le C$ and the following two properties. If $E$, with the norm of $U$, is embedded isometrically into the space $C(\Omega)$ of continuous functions on a compact space $\Omega$, then every projection of $C(\Omega)$ onto $E$ has norm at least $cn^{1/2}$. If $E$ has a subspace whose Banach--Mazur distance to $\ell^\infty_m$ is at most $\lambda$, then $m\le c^{-1}\lambda^2$.
\end{enumerate}
```

### 3. Section 1, first paragraph after Corollary 2 (O3)

O3 without any change.

Old:

```latex
Our proof gives $\norm J\le16$ and $\norm Q\le40$, with explicit formulas for $J$ and $Q$.
```

New:

```latex
Our proof gives $\norm J\le16$ and $\norm Q\le40$, so $C=640$, with explicit formulas for $J$ and $Q$.
```

### 4. Section 1, new paragraph after that (O1b)

O1b with a corrected citation of Theorem 5.1, see part B. The last two sentences are the remark of the auditor below O1c (Theorem 5.1 is about H^∞).

Old:

```latex
\cite[Theorem~3.2.1, p.~57]{Ki91}, but we give direct proofs.

```

New:

```latex
\cite[Theorem~3.2.1, p.~57]{Ki91}, but we give direct proofs.

Part (iv) shows that two theorems of Bourgain do not extend from $A$ to $U$. Let $P$ be a projection of $A$ onto an $n$-dimensional subspace $E$, $n\ge2$. Then $E$ is complemented in every space $C(\Omega)\supset E$ by a projection of norm at most $C'\norm P\log n$ with an absolute constant $C'$ \cite[Corollary~2.6]{Bo84}, and $E$ has a subspace of dimension $m\ge\delta n$ whose distance to $\ell^\infty_m$ is at most $\lambda$, where $\delta>0$ and $\lambda$ depend only on $\norm P$ \cite[Theorem~5.1]{Bo84}. (The second theorem is stated for $H^\infty$. It applies to $A$, because for $r<1$ the operators $f\mapsto P(f(r\,\cdot\,))$ map $H^\infty$ to $E$ with norm at most $\norm P$, and on $E$ they converge to the identity as $r\to1$.)

```

### 5. Section 1, "What was known" (F2)

F2 without any change.

Old:

```latex
and by related ideas Bourgain showed that $U^*$ is weakly sequentially complete and that every reflexive subspace of $U^*$ embeds in some $L^p$ with $1<p<\infty$. He also proved that $U$ is not isomorphic to $A$ \cite[pp.~947--948]{Bo83}.
```

New:

```latex
and by related ideas Bourgain showed in a note of 1982 (C.~R. Acad.\ Sci.\ Paris S\'er.~I \textbf{295}, 623--625) that $U^*$ is weakly sequentially complete and that every reflexive subspace of $U^*$ embeds in some $L^p$ with $1<p<\infty$. He also proved that $U$ is not isomorphic to $A$. We quote these results from \cite[pp.~947--948]{Bo83}.
```

### 6. Section 1, "As far as we know", first change (F1b)

F1b without any change.

Old:

```latex
We searched for an earlier answer and found none, but two texts were not accessible to us in full. One is \cite{LR07}.
```

New:

```latex
We searched for an earlier answer and found none, but three texts were not accessible to us in full. The first is \cite{Bo84b}, of which we read only extracts. The second is \cite{LR07}.
```

### 7. Section 1, "As far as we know", second change (F1c)

F1c without any change.

Old:

```latex
The other is the new edition of \cite{Bo84b} in the problem book of 1994 (Lecture Notes in Math.\ \textbf{1573}, Problem~1.2, p.~6), which may contain comments.
```

New:

```latex
The third is the new edition of \cite{Bo84b} in the problem book of 1994 (Lecture Notes in Math.\ \textbf{1573}, Problem~1.2, p.~6), which may contain comments. The editor of that chapter, Kislyakov, left out two problems of the edition of 1984 because they had been solved ``almost completely'' (p.~2), but he kept this one.
```

### 8. Section 6, proof of Corollary 2(ii) (O4)

O4 without any change.

Old:

```latex
Let $F\colon\ell^\infty_n\to\ell^2_n$ be the operator $(Fx)_k=\frac1n\sum_{l=1}^nx_le(-kl/n)$. Then $\norm{Fx}_2=n^{-1/2}\norm x_2\le\norm x_\infty$, and $\norm{Fe_l}_2=n^{-1/2}$.
```

New:

```latex
Let $F\colon\ell^\infty_n\to\ell^2_n$ be the operator $Fx=n^{-1/2}x$. Then $\norm{Fx}_2=n^{-1/2}\norm x_2\le\norm x_\infty$, and $\norm{Fe_l}_2=n^{-1/2}$.
```

### 9. Section 6, proof of Corollary 2(iv) (O1c)

Proof of the second auditor (O1c) with these changes. (1) λ in place of 2. (2) The lower bound for the 2-summing norm comes from the vectors x_i in the proof of (iii), so no citation is needed. (3) The letters P' and E_0 in place of R and F: R is a parameter in Table 1, and F is an operator in the proof of (ii). (4) The reason for the bound Cλ is given: on E the operator Q is the inverse of J.

Old:

```latex
gives $n^{1/2}\le K\norm Q\norm J\le KC$ for all $n$, a contradiction.
\end{proof}
```

New:

```latex
gives $n^{1/2}\le K\norm Q\norm J\le KC$ for all $n$, a contradiction.

(iv) Let $E=J(\ell^1_n)$ and $P=JQ$. Let $P'$ be a projection of $C(\Omega)\supset E$ onto $E$. Then $QP'J$ is the identity of $\ell^1_n$, and its $2$-summing norm is at least $n^{1/2}$, as the vectors $x_i$ in the proof of (iii) show. By Grothendieck's theorem the operator $QP'\colon C(\Omega)\to\ell^1_n$ satisfies $\pi_2(QP')\le K\norm{QP'}$ with an absolute constant $K$. So $n^{1/2}\le K\norm Q\norm{P'}\norm J\le KC\norm{P'}$. Now let $E_0$ be a subspace of $E$ whose distance to $\ell^\infty_m$ is at most $\lambda$. On $E$ the operator $Q$ is the inverse of $J$, so the distance of $Q(E_0)\subset\ell^1_n$ to $\ell^\infty_m$ is at most $C\lambda$. Since $\ell^1$ has cotype~$2$, it follows as in the proof of (i) that $m^{1/2}\le K'C\lambda$ with an absolute constant $K'$.
\end{proof}
```

### 10. Section 6, Corollary 9 (C9)

Part (iv) contains a second constant c. The proof of Corollary 9 and Remark 11 also cover (iv), because the proof of (iv) uses only J and Q.

Old:

```latex
hold for $\tU$ in place of $U$, with another absolute constant.
```

New:

```latex
hold for $\tU$ in place of $U$, with other absolute constants.
```

### 11. Provenance, first paragraph (O2)

The first new sentence is O2 without any change. The last four sentences are about (iv). **They differ from the order of 16:46 UTC, see part B, no. 2.**

Old:

```latex
Another AI agent, acting as a hostile auditor, derived every step of both versions again and found no error in the proofs.
```

New:

```latex
Another AI agent, acting as a hostile auditor, derived every step of both versions again and found no error in the proofs. A second auditor, also an AI agent, checked every step of the final version without having seen the first report, tested the result against the known theorems on $U$ and with small numerical examples, and found no error either. Corollary~\ref{cor:main}(iv) was added after this second audit. The agent that found the first version had proved it earlier, and the second auditor found it again without knowing this. The first auditor and one more AI agent checked the proof. Part~(iv) was not included in the reconstructions described below.
```

### 12. References, [Bo84b] (F1a)

F1a with "two scans", as the final version of `AUDIT-SECOND.md` asks (Section 6, note at F1a, and Section 9).

Old:

```latex
Lecture Notes in Math. \textbf{1043}, Springer, 1984, 5--7.
```

New:

```latex
Lecture Notes in Math. \textbf{1043}, Springer, 1984, 5--7. Read by us only in text extracts of two scans.
```

## B. Two corrections

**1. An OCR error in the proposal O1b.**

O1b said that E has a subspace whose distance to ℓ^∞_m is "at most 2", with m ≥ δn. The page image of [Bo84], p. 40, says something else (`../min-norm-lifting/audit/refs/acta-40.png`):

> THEOREM 5.1. Given M<∞, there exist δ=δ(M) and λ=λ(M) such that each n-dimensional norm-M complemented subspace E of H^∞ has a subspace F satisfying (i) dim F=m≥δn, (ii) d(F, l^∞_m) ≤ λ.

The text layer of the scan prints this λ as "2" (it also prints "λ=λ(M)" as "2(M)"). So the distance depends on M, and the paper now says so.

This also changes the best form of (iv). With the distance 2 in (iv), one more argument would be needed to contradict an extension of Theorem 5.1 to U. With every λ and the bound m ≤ c^(-1)λ² the contradiction is direct: for M = C the theorem would give δn ≤ m ≤ c^(-1)λ² for all n. The proof is the same.

`AUDIT-SECOND.md` still has the old wording in O1a, O1b and O1c.

**2. The second auditor is not the first who found (iv).** The order of 16:46 UTC says: "(iv) was found by the second auditor and checked by two other agents". The files say something else:

- `CONSTRUCTOR-3-ADDENDUM.md`, Corollary 3(b) and (c), 13:52 UTC, has the same statements with the same proofs. In (c) the statement is about factorizations of the identity of E through ℓ^∞. This is equivalent with the same constant, because ℓ^∞ and the bidual of C(Ω) are injective.
- `AUDIT-3.md`, Section 11: the first auditor checked them ("correct").
- They stayed out of the paper by the order of 13:56 UTC (`LOG.md`).
- The second auditor found them again without knowing this. He says so in `AUDIT-SECOND.md`, Section 9, and he adds: "So the Provenance must not name the second auditor as the source of the new part."

So the Provenance now says: proved earlier by the agent of the first version, found again by the second auditor, proof checked by the first auditor and one more agent (the coordinator), not included in the reconstructions.

## C. My check of (iv)

1. QJ is the identity, so P = JQ is a projection, its range is E = J(ℓ^1_n), dim E = n, and ‖P‖ ≤ ‖J‖‖Q‖ ≤ C.
2. Let P' be a projection of C(Ω) ⊃ E onto E. Then QP'J is the identity of ℓ^1_n. The vectors x_i in the proof of (iii) have norm 1, and the sums of abs(ξ(x_i))² are at most 1 for ‖ξ‖_∞ ≤ 1. So the 2-summing norm of the identity is at least n^(1/2).
3. Grothendieck's theorem gives π_2(QP') ≤ K‖QP'‖ for operators from C(Ω) to ℓ^1, for complex scalars too. [Bo84], p. 20, uses it in the same form. Since π_2(uJ) ≤ π_2(u)‖J‖, we get n^(1/2) ≤ KC‖P'‖.
4. On E the operator Q is the inverse of J. So a subspace E_0 of E and its image Q(E_0) have distance at most ‖Q‖‖J‖ ≤ C, and the distance of Q(E_0) to ℓ^∞_m is at most Cλ. The cotype 2 inequality in ℓ^1 for the images of the m unit vectors gives m^(1/2) ≤ K'Cλ.
5. So c = min(1/(KC), 1/(K'C)²) works. The case n = 1 is trivial.
6. Consistency: every n-dimensional subspace is complemented with a constant at most n^(1/2) (Kadec and Snobar), so the lower bound cn^(1/2) has the largest possible order. This is the known behaviour of ℓ^1_n.
7. "Do not extend from A to U" is right for both theorems: cn^(1/2) is larger than C'C log n for large n, and for Theorem 5.1 see part B.
8. Theorem 5.1 for A: for r < 1 the operators f ↦ P(f(r·)) map H^∞ to E with norm at most ‖P‖, and on the finite-dimensional space E ⊂ A they converge to the identity in norm. So for r near 1 they give a projection of H^∞ onto E with norm at most 2‖P‖. Bourgain himself says before the theorem that it is about "complemented subspaces of the disc algebra".

"Problem 2" of [Bo84b] is not mentioned in the paper or in the sheet text.

## D. Sources that I looked at for the changed places

| Statement | Source | Result |
|---|---|---|
| Corollary 2.6(ii): "If X is an n-dimensional subspace of A complemented by a projection P, then X is a P_λ-space with λ≤C(2) (log n) ‖P‖." | [Bo84], p. 20, page image | right |
| Theorem 5.1 | [Bo84], p. 40, page image | wording corrected, part B |
| F2: weak sequential completeness and reflexive subspaces of U* | [Bo83], p. 948, page image: "By using related ideas, a version of Havin's lemma [11] was derived in [7], implying in particular Proposition 6." | right; [7] is the note of 1982 |
| F2: volume and pages of the note | reference [7] of [Bo83]; zbMATH, Zbl 0504.42004 | right. We did not read the note itself. The paper quotes the results from [Bo83] |
| F1c: two problems "solved 'almost completely'" were left out | Lecture Notes in Math. 1573, p. 2 (free preview of the publisher) | right |
| F1c: the problem was kept as Problem 1.2, p. 6 | table of contents of the problem book of 1994 (text extract of a scan, `audit3/refs/ia_fts_1.txt`, line 9) | right |
| F1a, F1b: [Bo84b] was read only in extracts | `audit3/refs/ia_fts_1043e.txt` and `ia_fts_1043f.txt` (two different scans of the book of 1984); `source/hunt-2026-12-20/lit/X2.md`, `X4.md` | right |
