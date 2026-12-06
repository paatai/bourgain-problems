# bb-singular: AUDITOR2 (hostile audit of CONSTRUCTOR.md)

Role: AUDITOR2 (hostile auditor) for target bb-singular (Bourgain–Brezis, JEMS 9 (2007), Open Problems 3 and 4). Written 2026-12-05.

**Object.** `targets/bb-singular/CONSTRUCTOR.md` (the 906-line version present at audit time), read against the locked `NOTE.md`. Line numbers below refer to that version.

**Independence.** The first pass (§§0–9) was written after reading only `PROTOCOL.md`, `NOTE.md`, `CONSTRUCTOR.md`, `STATUS.md` (for citations) and the source texts listed in §9. The files `AUDITOR1.md`, `AUDIT.md`, `KILLER.md`, `ALT.md`, `BLIND1.md` and the other agents' code were not opened before the first pass was complete.

**Code.** `targets/bb-singular/code/auditor2/` contains four scripts; the fourth, `a2_crosscheck.py`, was written in the second pass (§10). They use exact arithmetic only (integers, `Fraction`, sympy polynomials), have their outputs saved next to them (`*.out`), and all end with `ALL VALID`. The two CONSTRUCTOR scripts were re-run, and their outputs are byte-identical to the saved ones (§8).

---

## 0. Verdicts

| Item | Verdict | Issues (all minor) |
|---|---|---|
| **T1**: Theorem A, $r(n)=\max(n\#n,n+1)$ (Open Problem 3) | **VALID** | none |
| **T1′**: Theorem A′, $r(n)\le n\#n+1$ via one matrix of rank $n-1$ ($n$ even) or $n-2$ ($n$ odd) | **VALID** | M1 (in a remark, not in the theorem) |
| **T2**: Theorem B, $l^*(n,m)=\max(n\#m,m+1)$ and consequences | **VALID WITH FIXES** | M2, M12 |
| **T3**: Theorem C, O1–O6 (Open Problem 4, partial) | **VALID WITH FIXES** | M3, M4 |
| **T4**: §8 table and Corollaries 8.1–8.3 | **VALID WITH FIXES** | M5, M6, M7, M8 |
| **Appendix A**: Bertini/transversality second proof | **VALID** | none |
| Scripts in `code/constructor/` | verify what §9 claims | M9, M10 |
| Hygiene | | M11 |

**Fatal issues:** none. **Serious issues:** none.

Every claim tagged PROVED in CONSTRUCTOR.md survived a line-by-line rederivation. Three claims were also re-verified as exact polynomial identities:
- the core identity $\sum_s\nu_s(\xi)M_s\xi=0$ of Lemma 3.1, with fully symbolic matrices;
- the bidiagonal minors of Lemma 3.2, with their exact signs;
- $q(\mathbf E)=\pm1$.

The remaining fixes are local:
- wording;
- one missing hypothesis in an edge case;
- two outdated upper bounds in the §8 table;
- the citation status of some table entries.

---

## 1. Issue list

### Fatal
None.

### Serious
None.

### Minor
Each item gives the location in CONSTRUCTOR.md, the problem, and the fix. Items marked *required* should be fixed before the claim is recorded as PROVED or the table is used.

**M1 (T1′; Remark 5.6, line 412). Degenerate example.**
- *Problem.* The FAILED verdict is correct, but the example given ("the restriction of $\mathbb H$ for $n=3$") works only when $M\in V_0$.
  - For $n=3$, every 5-dimensional subspace of $\mathbb R^{3\times3}$ is generated, by O2(i): $\binom32+2=5$.
  - So adding an invertible $M\notin V_0$ to the 4-dimensional $\mathbb H$-restriction always gives a generated space. The $n=3$ failure happens only when $M\in V_0$, and then $V=V_0$.
- *A genuine failure* with $M\notin V_0$ and $\dim V_0=n\#n$ exists for $n=7$:
  - $V_0=\mathbb RI\oplus W_7$ is the span of the 8 matrices of $\operatorname{Im}\mathbb O\times\operatorname{Im}\mathbb O\to\mathbb O$; here $W_7\subset\mathrm{Skew}_7$ is the 7-dimensional space of cross-product matrices.
  - $M=I+K'$ with $K'\in\mathrm{Skew}_7\setminus W_7$.
  - Then $V=\mathbb RI\oplus W_7\oplus\mathbb RK'$ satisfies (N) and $\dim V=9$. Each $\lambda I+K$ with $\lambda\ne0$ and $K$ skew is invertible, so $\Sigma_V\subseteq W_7\oplus\mathbb RK'$ and $V$ is not generated.
- *Checks.* `a2_generic_tests.py` [3] gives Prop. 3.4 rank 8 < 9, and the annihilator is verified at every sample point. Item [5] there confirms that the $n=3$ invertible variant succeeds when $M\notin V_0$.
- *Fix (required, one line).* Replace the example by the $n=7$ one, or add "with $M\in V_0$".

**M2 (T2; §0.2 lines 42–49, §6.1 line 435, §6.3 lines 474–483). "First order" is not stated.**
- *Problem.* Van Schaftingen's sentence defining $l^*(n,m)$ (quoted on line 435) does not say "of order 1". CONSTRUCTOR uses first-order operators throughout (§6.2, line 442), but never says that $l^*$ is defined for them.
- *Why it matters.* First order is the only reading compatible with V.S.'s (6.1), which uses Prop. 6.9 (order 1). For higher orders the minimum can fall below $\max(n,m+1)$:
  - take $n=3$, $m=1$, $A(D)u=(\Delta u,\partial_1^2u)$, of order 2 with $l=2$;
  - it is elliptic, since $A(\xi)=-(|\xi|^2,\xi_1^2)\neq0$ for $\xi\neq0$;
  - it is canceling, since $A(e_1)[\mathbb R]\cap A(e_2)[\mathbb R]=\mathbb R(1,1)\cap\mathbb R(1,0)=\{0\}$;
  - so with all orders allowed, $l^*(3,1)\le2<3=\max(n,m+1)$, contradicting (6.1).
- *Fix (required, wording).* State in Theorem B, in §0.2 and in §6.1 that $l^*$ is taken over first-order homogeneous operators, as V.S.'s (6.1) forces.

**M3 (T3; O3, lines 559–562 and 571). False for $n=1$.**
- *Problem.* The third bullet ("if $\det|_V$ is irreducible over $\mathbb R$, then $V$ is generated") fails for $n=1$: for $V=\mathbb R^{1\times1}$, $\det|_V=x$ is irreducible and $\Sigma_V=\{0\}$.
- The proof's sentence "An irreducible $\det|_V$ has degree $n\ge3$" silently assumes $n\ge3$.
- *Fix (required, trivial).* "Let $n\ge3$ be odd." Nothing downstream uses $n=1$.

**M4 (T3; O2(iii), lines 540 and 557). Converse argued only over $\mathbb R$.**
- *Problem.* For a field with $\#\mathbb K\ge3$, the boundary classification uses $P_kA_{n_k}(\mathbb K)$ with $P_k$ non-isotropic. But the converse step ("such spaces are not generated") is argued only over $\mathbb R$ ("diagonal blocks $I+\text{skew}$, which are invertible").
- Over $\mathbb K$ one needs $I+P_kA$ invertible for alternating $A$, i.e. that $P_kA_{n_k}(\mathbb K)$ has trivial spectrum. This is part of de Seguins Pazzis's Def. 5 / Thm 7 setting.
- *Fix (recommended).* Add one sentence with that citation. The real case is complete as written.

**M5 (T4; §8 rows 27 and 29, lines 642 and 644; note on line 613). Two upper bounds are outdated.**
- *Problem.* The upper bounds $27\#27\le50$ and $29\#29\le52$ are Adem's 1971 values, and both have been improved.
  - **Source.** C. Domínguez, K. Y. Lam, *Nonsingular bilinear maps revisited*, Proc. Roy. Soc. Edinburgh A 151 (2021) 377–390 (arXiv:1811.03200v2), Proposition 6.2 with table (6.5). It gives nonsingular bilinear maps of types $(27,27,49)$ and $(29,29,51)$.
  - The text describes the second explicitly: "a new type $\mathbb R^{29}\times\mathbb R^{29}\to\mathbb R^{51}$ ... It also gives an immersion of $\mathbb RP^{28}$ into $\mathbb R^{50}$".
- *Scope.* No other entry of their table improves a diagonal value for $n\le32$ (`a2_t4_checks.py` part (3)). Cassese's Table 2 also lists 49 and 51.
- *Availability.* STATUS.md cites this paper, so it was available.
- *Effect.* The brackets as stated remain true but are not the best known.
- *Fix (required).* Rows 27 and 29 should read $47\le r(27)\le49$ and $48\le r(29)\le51$, with upper source Domínguez–Lam 2021, Prop. 6.2. The sentence "The upper bounds are the entries of the table in J. Adem..." (line 613) needs the exception.

**M6 (T4; §8 note on line 655). Cassese's Table 2 is not mentioned.**
- *Problem.* Cassese (arXiv:2512.02784, Table 2) is the paper CONSTRUCTOR uses for Lam 1968. For $n=25,\dots,31$ it lists $[40,47],[42,48],[46,49],[46,50],[47,51],[47,54],[47,54]$.
- *Comparison.*
  - Six of the seven lower bounds are weaker than CONSTRUCTOR's. CONSTRUCTOR's follow correctly from (Imm) and Davis's table; I re-derived each.
  - At $n=25$, Cassese has $40>39$. Davis's table gives $P^{24}\not\subset\mathbb R^{37}$ [AG] and an immersion $P^{24}\subset\mathbb R^{39}$ [R70], so $\mathbb R^{38}$ is open and (Imm) cannot give 40. Cassese's only source is "see [1], [30]".
- *Fix (recommended).* Add one sentence noting Cassese's Table 2 and the $n=25$ discrepancy, and keep 39 as the bound CONSTRUCTOR can source.

**M7 (T4; §0.2 lines 64–67, Cor. 8.1). Three Lam-dependent facts are untagged.**
- *Problem.* Three statements are listed as "general facts" but are CITED (secondary) for part of their range:
  - "$r(2^k+1)=2^{k+1}$";
  - "the Bourgain–Brezis bound $2n-1$ is attained only at $n=2$";
  - $r(n)\le2n-2$ for $n\equiv1\pmod 8$.
- For $k\ge4$, and for $n\equiv1\pmod 8$ with $n\ge17$, all three depend on Lam 1968, Thm 5.5, which was seen only through Cassese, Prop. 3.3.
- *What was checked.* Cassese's use is internally consistent: Lam's map $\mathbb R^d\times\mathbb R^{d-1+\tau(2d-2,d-1)}\to\mathbb R^{2d-2}$ has $\tau\ge1$, since the top binary digit of $d-1$ is a counted position. The classical fact that $\binom{2a}{a}$ is even for $a\ge1$ is also consistent with a map $[d,d,2d-2]$ existing.
- *Fix (required, tags only).* In §0.2, tag all three CITED (secondary), as Cor. 8.1 and §10 risk 2 already do.

**M8 (T4; §8 and §10 risk 1). Table-only provenance of upper bounds is undisclosed.**
- *Problem.* §10 discloses that the nonimmersion inputs come from a secondary source (Davis's table). It does not say that the **upper** bounds for $n\ge11$ are equally table-only: the constructions behind Adem's table (Lam 1967; Adem 1968 and 1971; Milgram 1967) were not checked.
- For $n=32$, the map is Milgram's. Adem 1971 presents it as Prop. 5.1 and writes "We leave the proof as an exercise for the interested reader".
- *Consequence.* The exact values $r(11..16)$, $r(19)$, $r(21..24)$ and $r(32)$ each rest on one table entry on each side.
- *Fix (required, disclosure).* Add the upper-bound side to risk 1, and mark these rows "table-only". §6.1 below gives the row-by-row status.

**M9 (scripts; `code/constructor/cross_section_check.py` line 196). Sign not tested.**
- *Problem.* Part (B) compares the bidiagonal minors only up to sign (`abs(v[s-1]) == abs(...)`). So it does not test the sign $(-1)^{s+m+1}$ asserted in Lemma 3.2.
- The sign matters neither for independence nor for $|q(\mathbf E)|=1$, and it is correct: `a2_symbolic_lemmas.py` (2) verifies it exactly for $m\le9$ and $n=2,3$.
- *Fix:* optional.

**M10 (scripts; `code/constructor/symbolic_checks.py` line 28). $3\circ4$ printed but not asserted.**
- *Problem.* $3\circ4=4$ is printed but not part of the returned condition.
- Parts (2)–(4) are single-instance illustrations, as §9 says.
- `a2_t4_checks.py` (1) checks $3\circ4=4$, $4\circ6=8$ and the general Hopf–Stiefel facts.
- *Fix:* optional.

**M11 (hygiene; A.2 line 781, Appendix B lines 902–906). Publisher names.**
- *Problem.* Three publisher names appear in references. PROTOCOL says: "No company names in any math writing."
- *Fix (coordinator's call).* Under a strict reading, drop them and cite by series and volume (GTM 52, GTM 185, Progress in Math. 42). Not a mathematical issue.

**M12 (T2; §6.3(iii) proof, lines 493–495). Smaller $k$ not addressed.**
- *Problem.* The written computation of $4\circ6$ checks only $k=7$ and $k=8$; it says nothing about smaller $k$. This was flagged by blind reconstruction 2 (AUDIT.md) and is added here in the second pass.
- It is not a gap. $(x+y)^k=0$ implies $(x+y)^{k+1}=0$, so $(x+y)^7\neq0$ already excludes every $k\le7$. Directly, $\binom62=15$ is also odd.
- *Fix (optional).* Add that sentence.

**Notes (no action needed).**
- Theorem B(v)'s last clause ($\min(n,m)\le9$) rests on Shapiro's lecture-note Lemma 9 (secondary). Theorem B(vi) and Cor. 8.3 rest on Adams' theorems "as recalled". All of this is disclosed in §10, and I found no error.
- The statement of the Guillemin–Pollack transversality theorem (A.2) and of the resultant theorem (A.5) were not checked against the books. Both are standard, and their use is correct.

---

## 2. T1 (Theorem A): VALID

**Problem statement.** The quotes of Theorem 25, Remark 15 and Open Problem 3 were checked against the Bourgain–Brezis text (`/agent/work/zbC/r88.txt`, lines 1557–1660), including "Obviously $r(n)\ge n+1$ and from the preceding $r(n)\le2n-1$". In the source, (5.32) is a norm equivalence, so "condition (5.32)" in Remark 15 must mean (5.30), as CONSTRUCTOR says.

**§2.**
- Lemma 2.1 (systems ↔ subspaces) is correct. So is the reading $\langle L\xi,\eta\rangle=\eta^TL\xi$, which matches the symbol of $L^{(s)}(D)u=\sum L_{ij}\partial_ju_i$.
- Lemma 2.2 (a)–(d) is correct, including $n\#m\le mn$.
- Lemma 2.3: the 1-Lipschitz bound follows from $\big|\max_s|a_s|-\max_s|b_s|\big|\le\max_s|a_s-b_s|$, then taking the minimum over the compact set of $(\xi,u)$.
- Lemma 2.4 and Cor. 2.5 are correct. $\dim\ge m$ needs only $n\ge1$.

**Lemma 3.1(a).**
- Append column $i$ to $G(\xi)$, giving an $(m+1)\times(m+1)$ matrix with determinant 0.
- The cofactor of entry $(s,m+1)$ is $(-1)^{s+m+1}\det G(\xi)_{\hat s}$, so the expansion is exactly $\sum_s\nu_s(\xi)(M_s\xi)_i$.
- `a2_symbolic_lemmas.py` (1) verifies $\sum_s\nu_sM_s\xi\equiv0$ as a polynomial identity with **fully symbolic** $M_1,\dots,M_{m+1}$ and $\xi$, for $(m,n)\in\{(1,2),(2,2),(1,3),(2,3),(3,2),(3,3),(4,2)\}$.

**Lemma 3.1(b).**
- Independence of the $\nu_s$, together with Lemma 1.1, gives $\mathrm{span}\{\nu(\xi)\}=\mathbb R^{m+1}$. Homogeneity of degree $m\ge1$ handles $\xi=0$.
- Applying $c\mapsto M_c$ then gives the spanning claim.
- No (N) is used, as claimed.

**Lemma 3.2.**
- The block structure is correct: rows $t<s$ live in columns $\le s-1$ and rows $t>s$ in columns $\ge s$. The two triangular blocks have determinants $\xi_1^{s-1}$ and $\xi_2^{m+1-s}$.
- The **exact** sign formula $\nu_s=(-1)^{s+m+1}\xi_1^{s-1}\xi_2^{m+1-s}$ was verified symbolically for $m=1..9$ and $n=2,3$ (`a2_symbolic_lemmas.py` (2)).
- $\|E_s\|_{op}=1$ is correct.

**The polynomial $q$.**
- $q$ is homogeneous of degree $m(m+1)$ with integer coefficients.
- $q(\mathbf E)=\prod_s(-1)^{s+m+1}=(-1)^{(m+1)(m+2)/2+(m+1)^2}$. The computed values for $m=1..7$ are $-1,-1,1,1,-1,-1,1$, which agree with this closed form (`a2_symbolic_lemmas.py` (3)).

**Prop. 3.3.**
- Each factor $q(M_1,\dots,M_m,M_k)$ is a nonzero polynomial on $(\mathbb R^{m\times n})^l$, and the ring is a domain.
- $\mathrm{span}\,\mathbf M=\sum_k\mathrm{span}(M_1,\dots,M_m,M_k)$, and the non-injective spanning elements of each summand are non-injective elements of the sum. Correct.

**Thm 4.1.** Each step holds:
- $\mathcal O_d$ is open (Lemma 2.3).
- $\mathcal O_d$ is nonempty because $d\ge n\#m$: padding with zero matrices leaves the span unchanged.
- $Z(p_d)$ is closed with empty interior, so $\mathcal O_d\setminus Z(p_d)$ is open, dense in $\mathcal O_d$, and nonempty.
- The dimension is exactly $d$, by Cor. 2.5.
- Hostile probes, all answered:
  - Lemma 3.2 needs $n\ge2$ but no relation between $m$ and $n$, so $m\ge n$ is covered.
  - Repeated or zero entries in the tuple are allowed.
  - $n=1$ is correctly excluded: there (S) is impossible.

**Cor. 4.2.**
- Lemma 2.1 plus Thm 4.1 with $m=n$.
- The dichotomy uses Bott–Milnor–Kervaire: a nonsingular bilinear $[n,n,n]$ exists only for $n\in\{1,2,4,8\}$. It is correctly cited and correctly applied.

**Cor. 4.3.**
- (N): $\mu(\mathbf A+\varepsilon\mathbf B)\ge\mu(\mathbf A)-|\varepsilon|$, since $\|E_s\|_{op}=1$.
- (S): $\phi_k(\varepsilon)=\varepsilon^{m(m+1)}q(\mathbf E+\mathbf A'/\varepsilon)$ has leading coefficient $q(\mathbf E)=\pm1$. So there are at most $m(m+1)$ roots for each $k$, hence at most $(l-m)m(m+1)$ bad values of $\varepsilon$. Correct.

**Prop. 3.4.**
- (a) is correct.
- (b): $G(\xi)^T$ is onto by Lemma 2.4, so $\dim K_\xi=l-m$. The $l-m$ vectors $\nu^{\beta\cup\{j\}}(\xi)$ lie in $K_\xi$, are independent (each has entry $\pm\det G(\xi)_\beta\neq0$ at its own $j\notin\beta$, outside the common support $\beta$), and so span it. Under (S), $\bigcup_\xi K_\xi$ spans $\mathbb R^l$. Correct.
- Tested exactly on four non-generated (N)-spaces, where the sampled rank is $l-1$ and the closed-form annihilator is verified, and on five generated ones, where the rank is $l$ (`a2_generic_tests.py` [1]–[6]).
- The Grassmannian remark is correct: $\pi$ is open, and a dense open subset of the independent tuples in $\mathcal O_d$ maps onto a dense open set.

**Independent certificates (Cor. 4.3, my own implementation).** These were built independently of the constructor's scripts (`a2_generic_tests.py` [7]):
- **The cases.** $(n,m)=(5,5),(6,6),(7,7)$ from octonion restrictions; $(4,6)$ from $\mathbb R^4\times\mathbb R^6\to\mathbb O$; $(3,4)$ from $\mathbb R^3\times\mathbb H\to\mathbb H$ padded to $l=5$; and $(2,3)$ from $\mathbb H$.
- **(N).** The Hurwitz identity $\sum_s(u^TA_s\xi)^2=|u|^2|\xi|^2$ is checked exactly in polarized form, together with $\varepsilon^2\sum_s\|B_s\|_F^2<1$.
- **(S).** The $m+1$ forms $\nu$ of each subtuple $(1..m,k)$ have a full-rank exact evaluation matrix, so they are independent.
- **Result.** All pass. This independently gives $r(5),r(6),r(7)\le8$, $l^*(4,6)\le8$, $l^*(3,4)\le5$ and $l^*(2,3)\le4$.

---

## 3. T1′ (Theorem A′): VALID

- **Lemma 5.1.**
  - $MK=PDS=0$ and $W^TM=S^TDQ=0$.
  - Expanding $\det(A'+tD)$ multilinearly in the first $n-j$ columns gives degree $\le n-j$ in $t$, with $t^{n-j}$-coefficient $\det[e_1,\dots,e_{n-j},a'_{n-j+1},\dots,a'_n]=\det(S^TA'S)$.
  - $S^TA'S=(P^{-T}S)^TA(Q^{-1}S)=W^TAK$. Correct.
- **Lemma 5.2.** Correct.
- **Lemma 5.3.** I re-derived the $2\times2$ case:
  - $X_1=\begin{pmatrix}1&a\\0&b\end{pmatrix}$ and $X_2=\begin{pmatrix}0&c\\1&d\end{pmatrix}$, with $b=c=0$ forced.
  - $\det(X_1+tX_2)=t(d-a)$, so $d=a$.
  - $(-a,1)^T$ is a common kernel vector.
  - $Z=Y+sX_1+tX_2$ maps the basis $\{e_1,\xi_0\}$ to $\{e_2,e_1\}$, so it is invertible. Correct.
- **Thm 5.4.**
  - $n-j$ is odd, and $c\not\equiv0$ by Lemmas 5.2 and 5.3.
  - On the dense open set $\mathcal G$, $\det(A+tM)$ has exact odd degree, hence a real root.
  - $M$ itself is singular, and a dense subset of $V_0$ spans $V_0$. Correct.
  - $M\in V_0$ is allowed. In that case $V=V_0$, and the statement becomes Prop. 5.5.
- **Prop. 5.5.** Correct.
  - Consistency: $\mathbb RI\oplus W_7$ is non-generated and has no rank-5 element (its elements are $\lambda I+K$, of rank 7 or 6 or 0).
  - Likewise $\mathbb RI\oplus\mathrm{Skew}_3$ has no rank-1 element, and $\mathbb RI\oplus\mathrm{Skew}_6$ has no rank-5 element.
- **Exact tests.** Adding a random integer matrix of the prescribed rank produces a generated space in four cases (`a2_generic_tests.py` [4], [5], [6a], [6b]):
  - $n=7$ with $V_0=\mathbb RI\oplus W_7$, which is itself not generated;
  - $n=3$ with $V_0=\mathbb RI\oplus\mathrm{Skew}_3$;
  - $n=4$ with $V_0=\mathbb H$;
  - $n=6$ with $V_0$ the restriction $[6,6,8]$.
- **Remark 5.6:** see M1.

---

## 4. T2 (Theorem B): VALID WITH FIXES (M2, M12)

- **Van Schaftingen quotes.** Checked against the arXiv and published texts (`/agent/work/bbsing/vs_1104.0192.txt`, `vs_jems_published.txt`): Def. 1.1, Def. 1.2, Thm 1.3, §6.2 with footnote 3, Prop. 6.2, Prop. 6.9 (order 1), (6.1), "$7\le l^*(4,6)\le8$", $l^*(4,3)=4$ and $l^*(8,7)=8$. They agree.
- **Lemma 6.1.**
  - (a) and (b) are immediate.
  - (c) holds, including when $\pi:c\mapsto M_c$ is not injective. Since $0\in\Sigma'$, $\ker\pi\subseteq Z=\pi^{-1}(\Sigma')$, so $\mathrm{span}\,Z=\mathbb R^l$ iff $\mathrm{span}\,\Sigma'=\mathcal M_A$.
  - (d) holds in both directions.
  - The structural condition ($e_i\perp A(\xi_i)[V]$ iff $M_{e_i}\xi_i=0$) is correct.
- **(i) and the case $m\ge n$.** Thm 4.1 holds for all $m\ge1$, $n\ge2$, so $m\ge n$ is covered.
- **The lower bound $l^*\ge m+1$.** This is Lemma 2.4, which is V.S. Prop. 6.9.
- **(ii).** $l^*\ge n\#m\ge n\circ m$. The Hopf–Stiefel condition is correctly transcribed: $(x+y)^k=0$ in $\mathbb F_2[x,y]/(x^r,y^s)$ iff $\binom ki$ is even for $k-s<i<r$. For $m<n$, (S) is automatic.
- **(iii) $4\circ6=8$.**
  - $k=6$ fails: $\binom62=15$ is odd.
  - $k=7$ fails: $\binom72=21$ is odd.
  - $k=8$ works: the only $i$ is 3, and $\binom83=56$ is even.
  - Also $4\#6\le8$ by restricting $\mathbb O$, and an exact (N)+(S) certificate with $l=8$ is in §2. So $l^*(4,6)=8$.
- **(iv).** In $\mathbb F_2[x,y]/(x^n,y^m)$, the only surviving term of $(x+y)^{n+m-2}$ is $\binom{n+m-2}{n-1}x^{n-1}y^{m-1}$, and $(x+y)^{n+m-1}=0$ always. Hence $n\circ m=n+m-1$ iff that coefficient is odd.
  - Script check over $n,m\le64$: `a2_t4_checks.py` (1).
  - Source: Hopf–Stiefel, in the form of Shapiro's Theorem 6 (secondary).
  - The upper bound $n+m-1$ is V.S.'s (6.1); Thm B(i) also gives it.
- **(v).**
  - $l^*(n,1)=n$, $l^*(2,m)=m+1$ ($2\#m\le m+1$ by polynomial multiplication), $l^*(4,3)=4$, $l^*(8,7)=8$, and $l^*(3,4)=5$ ($3\#4=4$; independent certificate in §2).
  - The clause for $\min(n,m)\le9$ is CITED (secondary), as disclosed.
- **(vi).**
  - A nonsingular $[n,m,m]$ gives $n-1$ independent vector fields on $S^{m-1}$, so $n\le\rho(m)$ by Adams. Conversely, Hurwitz–Radon matrices give such a map.
  - Consistency check: $n\le\rho(m)\Rightarrow n\circ m=m$ for $m\le128$ (`a2_t4_checks.py` (1)).
- **Issue:** M2 (first-order operators must be stated).

---

## 5. T3 (Theorem C): VALID WITH FIXES (M3, M4)

- **O1 (any field).**
  - (a)⇒(b) and (b)⇒(a) are correct.
  - (b)⇔(c) is correct over any field: $-1$ is an eigenvalue of $-X/\mu$ whenever $\mu\neq0$ is an eigenvalue of $X$.
- **O2.**
  - (i) over $\mathbb R$: a trivial-spectrum space meets $\mathrm{Sym}_n$ only in 0, so $\dim\le\binom n2$. Correct.
  - (i) over any field: de Seguins Pazzis Thm 1, quoted correctly (checked against `/agent/work/constructor_bb/dsp.txt`, together with Def. 1, Def. 5, Thm 7 and Cor. 8).
  - (ii): $\mathbb KI\oplus NT_n$ and $\mathbb RI\oplus\mathrm{Skew}_n$ are both correct, including (N) via $K=\eta\xi^T-\xi\eta^T$. $\Sigma_V\subseteq\mathrm{Skew}_n$ holds for every $n$, even when $n$ is even and a skew $K$ is invertible.
  - (iii): the reduction and the passage to spans are correct; Cor. 8 is quoted verbatim. Issue: M4.
- **O3.**
  - "Only if": $t_h=0$ is forced because $A_0\notin H$. So $\Sigma_V=H$, and $x_1\mid\det|_V$ by Lemma 1.1. Correct for odd $n\ge3$.
  - Issue: M3 ($n=1$).
- **O4′.**
  - (a) is Prop. 3.3.
  - (b) holds even for dependent tuples, since $f_{\mathbf A}=\det|_V\circ L$ with $L$ onto. Both factors of a putative $\ell h$ stay nonconstant, because a nonzero homogeneous polynomial of positive degree is not constant on $V$.
  - (c) follows from Hurwitz–Radon and openness.
- **O5** is Prop. 3.4.
- **O6.**
  - Semidefinite forms: the zero set is the radical.
  - Indefinite forms: the isotropic vectors span.
  - The signature of $\det$ on $\mathbb R^{2\times2}$ is $(2,2)$, so any subspace of dimension $\ge3$ meets both definite planes. Correct.

---

## 6. T4 (§8): VALID WITH FIXES (M5–M8)

### 6.1 Row-by-row status of the table

Status codes:
- **E**: elementary, checked in this audit (Hopf–Stiefel values by script; $\mathbb C/\mathbb H/\mathbb O$ restrictions certified by the exact Hurwitz identity; Hurwitz–Radon).
- **P**: value read in a primary text consulted here (Adem 1971 table; Domínguez–Lam 2021).
- **S**: secondary source (Davis's table; Shapiro's notes; Cassese).
- **T**: table-only: the value comes from a table, and the underlying construction or proof was not checked.

The nonimmersion lower bounds read "$P^k\not\subset\mathbb R^j\Rightarrow n\#n\ge j+2$, with $k=n-1$". Each was re-derived from Davis's encoding ($n=2^i+d$, $m=2^{i+1}+e$, plus the exceptional cases on the right of his table). Each was also matched to the theorem credited in Davis's chronological list, with that theorem's hypotheses checked:
- **[BB]** "if $n=2^r+2$, $n>6$, then $n$ not imm $2n-5$": gives $P^{10}\not\subset\mathbb R^{15}$ and $P^{18}\not\subset\mathbb R^{31}$; also $P^{11}$ and $P^{19}$ by restriction.
- **[G]** "if $n=2^r+4$, then $n$ not imm $2n-7$" and "13 not imm 21": gives $P^{12}\not\subset\mathbb R^{17}$, $P^{20}\not\subset\mathbb R^{33}$ and $P^{13}\not\subset\mathbb R^{21}$; also $P^{14}$ by restriction.
- **[J]** "$2^r-1$ not imm $2^{r+1}-2r-(3,2,2,4)$ if $r\equiv(0,1,2,3)\bmod4$": gives $P^{15}\not\subset\mathbb R^{21}$ and $P^{31}\not\subset\mathbb R^{52}$. I also saw this statement in a bibliographic record of James's paper.
- **[AG]** "$n\equiv1\bmod4$, $\alpha(n)=3$, $n>16$, then $n$ not imm $2n-5$": applies to $n=21,25$, so $P^{21}\not\subset\mathbb R^{37}$ and $P^{25}\not\subset\mathbb R^{45}$; also $P^{22},P^{23},P^{24}$ and $P^{26},P^{27}$ by restriction.
- **[R85]** "$n\equiv4\bmod8$, $\alpha(n)=3$, then $n$ not imm $2n-10$": applies to $n=28$; also $P^{29}$ by restriction.
- **[AD]** (part of D84 with $m=13$): $P^{30}\not\subset\mathbb R^{46}$.

| $n$ | $n\#n$ (CONSTRUCTOR) | lower bound, status | upper bound, status | audit |
|---|---|---|---|---|
| 2, 4, 8 | 2, 4, 8 | trivial (E) | $\mathbb C,\mathbb H,\mathbb O$ (E) | ✓ |
| 3, 5, 6, 7 | 4, 8, 8, 8 | HS (E) | restrictions of $\mathbb H$, $\mathbb O$ (E) | ✓ |
| 9 | 16 | HS (E) | Hurwitz–Radon $[9,16,16]$ (E) | ✓ |
| 10 | 16 | HS (E) | normed $[10,10,16]$ (S: Shapiro, Cassese; T: Adem) | ✓ |
| 11, 12 | 17 | [BB] (S) | Adem 17 (P; T); Yiu "12#12 = 17" (S, quoted in STATUS.md, not seen by me) | ✓ |
| 13 | 19 | [G] (S) | Adem 19 (P; T); Domínguez–Lam mention Lam's $[13,13,19]$ map (P for the mention; map not checked) | ✓ |
| 14, 15 | 23 | [G] (S) | Adem 23 (P; T) | ✓ |
| 16 | 23 | [J] (S) | Lam 1967 via Adem (P; T); Shapiro's notes state "16 # 16 = 23" (S) | ✓ |
| 17, 18 | 32 | HS (E) | Adem 32 (P; T) | ✓ |
| 19 | 33 | [BB] (S) | Adem 33 (P; T) | ✓ |
| 20 | 33–35 | [BB] (S) | Adem \*35 (P; T) | ✓ (open; Cassese agrees) |
| 21 | 35 | [G] (S) | Adem 35 (P; T) | ✓ |
| 22–24 | 39 | [AG] (S) | Adem 39 (P; T) | ✓ |
| 25 | 39–47 | [AG] (S); Cassese claims 40 (M6) | Adem \*47 (P; T) | ✓ (M6) |
| 26 | 47–48 | [AG] (S) | Adem \*48 (P; T); equals Domínguez–Lam $(26,26,48)$ | ✓ |
| 27 | 47–50 | [AG] (S) | **49** (Domínguez–Lam, P; T) | **M5** |
| 28 | 47–50 | [AG] (S) | Adem \*50 (P; T) | ✓ |
| 29 | 48–52 | [R85] (S) | **51** (Domínguez–Lam, P; T) | **M5** |
| 30, 31 | 48–54 | [R85], [AD] (S) | Adem \*54 (P; T) | ✓ |
| 32 | 54 | [J] (S) | Milgram's map, Adem Prop. 5.1, "proof as an exercise" (T) | ✓ (M8) |
| 33 | 64 | HS (E) | Lam 1968, Thm 5.5, via Cassese Prop. 3.3 (S) | ✓ (M7) |

**Script check.** `a2_t4_checks.py` (2) re-parses Adem's table and Davis's table from the local text copies. It confirms that every CONSTRUCTOR row equals $\max(\text{HS},\ \text{Davis}+2)$ on the lower side and Adem's entry on the upper side ($2n-2$ at $n=33$), and that each credit tag matches. It also confirms that **every unstarred Adem entry equals the lower bound**, which is CONSTRUCTOR's claim on line 613. The $r(n)$ column is $\max(n\#n,n+1)$ throughout.

The (Imm) quote matches Adem 1971 §6 verbatim. A bilinear map is skew-linear, and the direction used (bilinear with $t>n$ gives an immersion in $\mathbb R^{t-1}$) is the one stated there.

### 6.2 Corollaries

- **Cor. 8.1** ($r(n)\le2n-2$; PROVED for $n\not\equiv1\bmod8$).
  - Polynomial multiplication over $\mathbb A\in\{\mathbb C,\mathbb H,\mathbb O\}$ is nonsingular via the top coefficients. $\mathbb O$ has no zero divisors, and associativity is not needed.
  - The case arithmetic is correct: $n$ even gives $N=n$, $a=2$; $n\equiv3\bmod 4$ gives $N=n+1$, $a=4$; $n\equiv5\bmod8$ gives $N=n+3$, $a=8$. All three yield $2N-a=2n-2$.
  - Script: checked for all $n\le20000$ with $n\not\equiv1\bmod 8$. Also, $(2^k+1)\circ(2^k+1)=2^{k+1}$ for $k\le11$, and every table upper bound is $\le2n-2$ (`a2_t4_checks.py` (4)).
  - Lam-dependent parts: M7.
- **Cor. 8.2** ($2n-6\log_2n-4\le r(n)$). The derivation is correct given D84, whose statement I checked against Davis's list ("2(m+a(m)-1) not imm 4m-2a(m)").
  - $m$ is the maximal integer with $h(m)\le N$; it exists since $h(m)\ge2m$.
  - Maximality gives $h(m+1)\ge N+1$, i.e. $4m\ge2N+2-4\alpha(m+1)$.
  - $m+1\le N/2+1\le N$, so $\alpha(m),\alpha(m+1)\le\log_2N+1$.
  - $\mathrm{Imm}(P^N)\ge4m-2\alpha(m)+1\ge2N-6\log_2N-3$, using restriction to $P^{h(m)}\subseteq P^N$.
  - Then (Imm) gives $r(n)\ge2(n-1)-6\log_2(n-1)-2\ge2n-6\log_2n-4$. For $n\in\{4,8\}$ the bound is negative anyway.
  - Script: each inequality in the chain is verified for all $2\le N\le2\cdot10^6$, and the bound holds against every table row (`a2_t4_checks.py` (5)).
  - D84 itself is secondary (from Davis's table); this is disclosed.
- **Cor. 8.3** ($r(n)=n+1$ iff $n\in\{2,3,4,7,8\}$). Correct:
  - $w_1(\nu)=(k+1)w_1(\gamma)$, so $\nu\cong\gamma$ for even $k$ and $\nu$ is trivial for odd $k$.
  - In $\widetilde{KO}$ this gives $(k+1)x=0$ or $(k+2)x=0$, hence $2^{\phi(k)}$ divides $k+1$ or $k+2$.
  - The values $\phi(8..15)=4,5,6,6,7,7,7,7$ are correct.
  - Script: exhaustive for $k\le10^4$, the surviving $k$ are exactly $\{1,2,3,6,7\}$ (`a2_t4_checks.py` (6)).

---

## 7. Appendix A: VALID

- **A.1.** The Schur complement rank formula is correct, $\partial\varphi/\partial\mathsf D=\mathrm{id}$, and the regular value theorem applies.
- **A.2.**
  - $F(t,\mathbf A)=\sum t_iA_i$ is a submersion on $(\mathbb R^d\setminus0)\times S$. Parametric transversality then gives (T) for a.e. $\mathbf A$, intersecting over finitely many $k$.
  - (T) at $X=0$ is impossible for $d<n^2$, so (T) forces independence; here $d\le2n-1<n^2$.
- **A.3.** A nonzero kernel element of $\Phi_{\epsilon_1}$ exists because $d>n$. By (T), $d\varphi_X(V)=\mathbb R^{k\times k}$, so $\varphi|_V$ is open near $X$ and some $Y$ has $\mathrm{rank}\,\varphi(Y)=k-1$. Correct.
- **A.4.** Jacobi's formula; $\mathrm{adj}(Y)=c\,vw^T$ with $c\ne0$ at rank $n-1$; and (N) gives $d(\det|_V)_Y\neq0$. Correct.
- **A.5.**
  - Only the identity and the $n$-cycle are supported, so $f_0=b(x,z)+(-1)^{n-1}y^n$.
  - Smoothness: $y_0=0$; Euler gives $x_0=c_iz_0$; and $\nabla b=b_i\nabla(x-c_iz)\neq0$ if $z_0\neq0$. So only the trivial common zero exists. I re-derived this by hand for all $n$.
  - The resultant step and the step "a factorization forces a singular point, since two plane curves meet" are correct.
  - The restriction $t_4=\dots=t_d=0$ keeps both factors nonconstant. Correct.
- **A.5′.** Not used, and labeled as such.
- **A.7.**
  - The implicit-function graph is correct. Under $\Sigma_V\subseteq\ker\ell$, either $\ell(u)=0$, which forces $\ell\equiv0$, or $\tau$ is linear.
  - In the second case an open subset of $H$ lies in $Z(g)$, so $g|_H\equiv0$ and $\ell\mid g$. Correct.
  - Only "no real linear factor" is used, so squarefreeness is not even needed.
- **A.8, A.9.** Correct. The set "$\mathcal O_d$ minus a null set minus $Z(\Delta)$" has positive measure. The parity variants (odd: A.5 plus O3; even: A.3 plus Prop. 5.5) are correct.

---

## 8. Scripts

**CONSTRUCTOR's scripts** were re-run, and both outputs are byte-identical to the saved `.out` files. Both end with `ALL VALID`.

`cross_section_check.py`:
- (A) The identity on random integer data. Valid evidence, now superseded by the symbolic proof check in `a2_symbolic_lemmas.py` (1).
- (B) The bidiagonal tuple, up to sign only (M9).
- (C) The restrictions of $\mathbb H$ and $\mathbb O$: evaluation on the full simplex lattice $\{|\alpha|=n\}$, which is unisolvent for forms of degree $n$, gives the **exact** coefficient rank, $3<4$ and $7<8$; the perturbed versions reach full rank. The logic is sound.
- (D) Cor. 4.3 certificates for $n=2..9$: (N) via the composition identity plus $\varepsilon^2\sum\|B_s\|_F^2<1$; independence via full-rank evaluation. The logic is sound, and this proves $r(n)\le\max(n\#n,n+1)$ for $n\le9$ exactly.

`symbolic_checks.py`:
- (1) Hopf–Stiefel values (M10).
- (2) Gröbner smoothness for $n=2..7$.
- (3) Jacobi's formula and $\mathrm{adj}=c\,vw^T$ on one instance.
- (4) Lemma 5.1 on one instance.
- These are illustrations, as §9 of CONSTRUCTOR says. They are not used in any proof.

**AUDITOR2 scripts** (`code/auditor2/`, exact; the outputs are saved):
- `a2_symbolic_lemmas.py` (sympy, about 2.5 min):
  - (1) Lemma 3.1(a) as a polynomial identity with fully symbolic matrices;
  - (2) Lemma 3.2 with exact signs, $m\le9$, $n=2,3$;
  - (3) $q(\mathbf E)=\pm1$ for $m\le7$;
  - (4) $\mathbb RI+\mathrm{Skew}_3$ has exact coefficient rank $3<4$.
- `a2_generic_tests.py` (standard library, under 1 s):
  - the octonion table is a composition algebra;
  - Prop. 3.4 on non-generated (N)-spaces: $\mathbb RI+\mathrm{Skew}_4$ (rank $6<7$), $\mathbb RI+W_7$ ($7<8$) and the M1 example ($8<9$), each with the closed-form annihilator verified;
  - Thm 5.4 for $n=3,4,6,7$, where the rank is full;
  - the $n=3$ invertible variant;
  - six independent Cor. 4.3 certificates, including the rectangular $(4,6)$, $(3,4)$ and $(2,3)$.
- `a2_t4_checks.py` (standard library, about 10 s):
  - Hopf–Stiefel facts by two independent computations;
  - Thm B(iv) for $n,m\le64$;
  - the (vi) consistency check;
  - the full §8 table re-derived from the re-parsed Adem and Davis texts;
  - the Domínguez–Lam improvements;
  - Cassese's lower bounds for comparison;
  - Corollaries 8.1, 8.2 and 8.3 as described in §6.2.
- `a2_crosscheck.py` (second pass, standard library, under 1 s): Yiu's $[10,10,16]$ and the Cor. 4.3 recipe at $n=10$; see §10.

---

## 9. Sources consulted (read-only; large files in `/agent/work`, not committed)

**Consulted:**
- Bourgain–Brezis, JEMS 2007: `/agent/work/zbC/r88.txt`.
- Van Schaftingen, arXiv:1104.0192 and the published JEMS text: `/agent/work/bbsing/vs_1104.0192.txt`, `vs_jems_published.txt`.
- Adem 1971 (table, §5, §6): `/agent/work/bbsing/adem1971.txt`.
- Davis's table, including the chronological list and references: `/agent/work/bbsing/davis_immtable.txt`.
- Domínguez–Lam: `/agent/work/bbsing/dominguez_lam_1811.03200.txt`.
- Shapiro's notes: `/agent/work/bbsing/shapiro_talca1999.txt`.
- Cassese: `/agent/work/zbC/arxiv2512.02784.txt`.
- de Seguins Pazzis: `/agent/work/constructor_bb/dsp.txt`.

**Not consulted (paywalled or not found):**
- the original nonimmersion papers [BB], [G], [AG], [R85], [AD]; for James 1963 only the statement of Thm 1.1 was seen;
- Lam 1967 and 1968; Milgram 1967;
- Adams 1962; Jouanolou; Guillemin–Pollack; Cox–Little–O'Shea.

The audit marks the table entries that depend on these sources as S or T (§6.1).

---

## 10. Second pass: cross-check against the other agents' files

Read only after §§0–9 were written:
- `AUDIT.md`, the coordinator's record;
- `AUDITOR1.md`, which audits ALT.md, not CONSTRUCTOR.md;
- `KILLER.md`, read only for its T2 and T4 items;
- KILLER's `code/killer/kv5_n10_certificate.*`.

The verdicts in §0 are unchanged.

**Independent agreement.**
- KILLER §3 found the first-order caveat independently (= M2), with an order-2 counterexample of the same kind. KILLER also reports that the journal section containing V.S.'s definition is titled "First-order canceling operators", which supports the first-order reading.
- Blind reconstruction 2 (as recorded in AUDIT.md) found independently that O3 is false for $n=1$ (= M3).

**Items raised elsewhere, checked here.**
- **The written $4\circ6$ check omits $k=6$** (blind reconstruction 2). This is harmless, and recorded as M12.
- **Hypotheses of the division-algebra theorem** (AUDITOR1 raised this for ALT). For CONSTRUCTOR's Cor. 4.2 the cited Bott–Milnor note (Bull. AMS 64 (1958) 87–89) states exactly what is used, as its Corollary 1: "The vector space $R^n$ possesses a bilinear product operation without zero divisors only for $n$ equal to 1, 2, 4 or 8". I checked this read-only against the journal's text. No unit and no associativity are assumed, so no isotope reduction is needed. No issue.
- **Baum–Browder attribution** (KILLER). The point concerns STATUS.md's "Imm(RP¹⁰) = 16 (Baum–Browder)". CONSTRUCTOR credits [BB] only with nonimmersions ($P^{10},P^{11}\not\subset\mathbb R^{15}$ and $P^{18},P^{19}\not\subset\mathbb R^{31}$), which is correct by Davis's list plus restriction (§6.1). No issue for CONSTRUCTOR.
- **Row $n=10$ can be upgraded to elementary.** KILLER's kv5 checks Yiu's signed intercalate $[10,10,16]$ formula exactly. Independently, `a2_crosscheck.py` copies only that $10\times10$ sign table, then:
  - re-checks the Hurwitz identity with the auditor2 code, in polarized exact form;
  - runs CONSTRUCTOR's own Cor. 4.3 recipe at $n=10$: $l=16$, $\mathbf B=(E_1,\dots,E_{10},E_{11}\times6)$, $\varepsilon=1/6$, $\varepsilon^2\sum\|B_s\|_F^2=25/36<1$.
  - Both (N) and (S) are certified, and the output ends `ALL VALID`.
  - So $r(10)=16$ is now exact within the project (status E in §6.1). Remark 4.4 and §9(D) ("for $n\le9$") may be extended to $n=10$ by citing kv5 or `a2_crosscheck.py`. Optional.
