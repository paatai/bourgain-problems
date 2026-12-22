# Hostile audit of the note "A betting argument for the Dunford-Pettis property" (P035, by-product)

Auditor: independent AI worker (not the author; I also wrote `AUDIT-BETTING.md`). 22 December 2026.
Not refereed, not checked by a human.

Frozen texts (folder `audit-note/`):

| | tex | pdf |
|---|---|---|
| version 1 | `NOTE-frozen-1911.tex`, sha256 601baee32261229392f36c49cd4ad83590e6cd273acbe5cd79ecef2c526a989a | 43ea61ae... |
| version 2 | `NOTE-frozen-v2.tex`, sha256 0b3873be44f8fcab6f88c5a4bbd0ea0a1547d6ce378763e7596d33dc9b3dc9d5 | 120376a1... (19 pages) |
| **version 3** | `NOTE-frozen-v3.tex`, sha256 a841ebe5cd28bcc5fc1d614bb369a67a9c2408f3efbde9d180651863a188e6a0 | 498c1694... (19 pages) |
| final variant `other-read` (version 3 + N19 + Provenance) | `NOTE-v4-other-read.frozen.tex`, sha256 bf7f38078d503433134202c162386214dd685258c6115469ae517ee88d58f613 | f429f1b6... (19 pages) |
| second proof of Theorems 1 and 2 | `BLIND-NOTE.frozen.md`, sha256 7cf8ce8387624e2a5c2695ffe4865265f371f5d589e61aa7640571b748d2a402 | - |
| first reconstruction (Corollaries 13, 16) | `BLIND-BETTING.frozen.md`, sha256 13cd0b10da26fb23c9e02f505e3d4c48d6d8a39e486e284eb3b3eee69f056b60 | - |

Lists of changes: `CHANGES-v1-v2.frozen.md`, 82d42f7c..., and `CHANGES-v2-v3.frozen.md`, 808e3bc7... I compared the tex files word by word: the 18 changes and the 16 changes in the lists are all changes.
Numbers of theorems and equations are the same in all versions. "l. a/b" means line a of version 1 and line b of version 2. Lines of version 3: the same as in version 2 up to l. 113, then +2 (in the references +4 after [Bo81]).

**FINAL VERDICT ON THE NOTE (20:33 UTC, machine clock): version 3 is VALID.** All statements and proofs are right as far as I can see; I found no gap.
All required corrections of the first verdict are entered. One sentence on the use of AI systems in other papers should be made fairer (N19, Section 6); this is not mathematics.
Versions 1 and 2 were VALID WITH MINOR FIXES: one definition (before Proposition 24) was too wide and made the proof of Proposition 24 false as written (N1), and one conclusion in Remark 17 was not what the quoted proposition gives (N2).

**SECOND PROOF, `BLIND-NOTE.md` (20:50 UTC, machine clock): VALID. It is a complete and right proof of Theorems 1 and 2** (Section 12). The first reconstruction, `BLIND-BETTING.md`, is also complete and right (Section 12.7).
**FINAL TEXT:** the variant `other-read` fits the facts; I recommend one more change of wording in the Provenance (N20, Section 12.6).

I read the note completely four times (version 1, version 2, and version 2 again before this final verdict), and all changed passages of version 3 and of the final variant.
An AI audit is not a referee report. No human has checked the proofs.

---

## 1. Claims as stated

- (T1) L_1[0,1]/Y_A and all its duals have the DPP for every set A of Haar functions (Theorem 1).
- (T2) F(V), Lip_0(V) and all further duals have the DPP if V is an increasing union of vertex sets of equal-path graphs (Theorem 2); also for the recursive graphs of Corollary 16.
- (T3) A(D), H^inf(D) and all their duals have the DPP (Bourgain 1984; other proof) (Theorem 3); the same for the lexicographic half plane (Theorem 4).
- General results: property (L) for trees with overshoot constant (Theorem 12), for continuous martingales (Theorem 19), for simple binary trees (Theorem 21); a statement on the ball that is weaker than the DPP of H^inf(B_d) (Proposition 23); a sufficient condition for the bidisc (Proposition 24).

## 2. Does it answer the question of the sheet?

No. P035 asks for the DPP of the biduals for d >= 2. No case is decided. The note says so clearly: abstract, Section 1.1 (in italics), Section 7.

## 3. Verdict per statement

| Statement | line v1/v2 | Verdict |
|---|---|---|
| Lemma 5 | 121/127 | valid |
| Proposition 6 (i)-(iv), all duals | 144/150 | valid |
| Lemmas 7, 8 | 167, 183 / 173, 189 | valid |
| Proposition 9 (criterion) | 198/204 | valid |
| Lemma 10, strategy, Proposition 11 | 237-374 / 243-380 | valid (change 9 is correct) |
| Theorem 12, Corollary 13 | 394, 410 / 400, 416 | valid |
| Remark 14 (infinite trees) | 418/424 | valid |
| Lemma 15, Corollary 16 | 425, 435 / 431, 441 | valid |
| Text on the completion of V (new) | - / 459 | valid; the Hausdorff dimensions have no proof or source (N18) |
| Remark 17 | 453/461 | valid after the minor fix N2 |
| Remark 18 (example) | 457/465 | valid (enumerated by computer) |
| Theorem 19 | 479/487 | valid |
| Lemma 20 | 526/534 | valid |
| Theorem 3 | 534/542 | valid |
| Theorem 4 | 542/550 | valid |
| Theorem 21 | 555/563 | valid |
| Theorem 1 | 74, 582 / 74, 590 | valid; shorter proof possible (N9) |
| Proposition 22, Theorem 2 | 599, 615 / 607, 623 | valid |
| Diamond graph with countable branching | 619/627 | valid |
| Proposition 23 | 631/639 | valid |
| Proposition 24 | 644/652 | **not valid as written; valid after N1** |
| Section 1.4, projections on Lip_0(V) (new) | - / 109 | valid |

## 4. Step-by-step check of the statements that were not in the texts audited before

Lemmas 5, 7, 8, 10 and Propositions 9, 11 are, up to notation, the text audited in `AUDIT-BETTING.md`; I read them three times again. The parameters (3.1) are the ones that were tested there with `audit-betting/check_path.c`.

**Proposition 6(ii), passage to all duals. OK.**
Local reflexivity is used twice: for E* with the spaces span(y_i) in E*** and span(x_i) in E** (this gives T with <x_i,Ty_j> = <x_i,y_j>), then for E with span(x_i) in E** and span(Ty_i) in E* (this gives S).
For u in B_{E*} the functional x -> <Sx,u>/2 on span(x_i) has norm <= 1. Its Hahn-Banach extension lies in B_{E***}, and F-nullity of (x_i) in E** is tested with exactly these functionals. The same holds for (Ty_i/2).
So N(E**;F,G,d) <= N(E;F,G,d/4). The moduli do not change, only d. By induction all even duals have (L); the odd duals and a predual have the DPP because the DPP passes from E* to E.
No class of finite-dimensional spaces that is closed under biduals is needed, and ultraproducts are not used.
Remark: (L) is symmetric. If Z* has (L), then Z has (L) with F and G exchanged. So all duals even have (L).

**Remark 14, infinite trees. OK.**
T_{a,K} is finite because all nodes have finitely many children. The norm of M(T_{a,K},W) is the maximum over all nodes by (4.1), so the embedding is isometric. The limit along an ultrafilter has increments in W_Q because W_Q is a closed subspace of a finite-dimensional space.

**Lemma 15. OK.** Finite sets V_K, base point in V_1, left inverse of norm one by an ultrafilter limit of values.

**Remark 17. The example is OK, the last conclusion needs N2.**
Proposition 6(iv) says: if the finite l_inf-sums have (L) uniformly, then the infinite sum has (L). So the failure of the DPP for the sum shows that the finite l_inf-SUMS of the spaces M(T_n,W_n) do not have (L) uniformly. The text says it for the spaces themselves. (This is also true, but for another reason: by (iii) the spaces l_2^n would have (L) uniformly, and the unit vector bases are systems with d = 1 and F_m = G_m = {|A| <= m^2}.)

**Remark 18. OK.** The simple paths from s to t have 3, 3, 3 and 5 edges; the condition of Corollary 16 holds; no pair of terminals makes the graph an equal-path graph (`check_structure.txt`, D).

**Theorem 19 in the form of the note. OK.**
Optional stopping on [0,inf] for bounded continuous martingales needs only that Sigma_0 contains the null sets; F2 is avoided because X° contains only g for which M_g has a continuous version. The hitting times tau_r are stopping times without right-continuity (closed sets, continuous paths). They do not depend on J. Uniform continuity on the compact interval [0,inf] gives finitely many steps at each point. M_{x_i}(0) is constant, so Phi_0 is a constant and E[Phi_0 g(Z)] = 0. C = 11 and 2C+6 = 28 are right.

**Theorem 4. OK.** f^0 is in H^inf(T), f(zeta_1,.) is in H^inf(T) for almost every zeta_1, means and Poisson extensions are multiplicative there; at the time 1 the two formulas agree. u in H_X gives u^(-n) = 0 for n in P without 0, and Z^2 is the union of P and -P. So H_X = X.

**Theorem 21, no overshoot constant. OK.**
(5.1): between two integer times M_f is f(Q_r) + (f(Q')-f(Q'')) times a stopped Brownian motion with values in [-p,1-p]; this is a martingale with the right limits for every p in (0,1). No lower bound for p is used.
H_X: for W_Q = {0} the function g has mean 0 at Q, M_g moves only in the step that starts at Q, and M_x stands still there for x in X. So M_x M_g is a martingale, and u in H_X gives u(Q') = u(Q'').
A discretised version was tested by Monte Carlo (Section 7, `check_embedding`).

**Theorem 1. OK.** E_K(E) is M(T_K,W) with W_I = {0} for I in A and W_I full otherwise. E_K maps E into itself. The weak* limit is a left inverse. The set A is arbitrary; only finite trees are used. The function 1 is treated correctly (l. 590/598): f -> f - int f maps E into itself.
Since p = (1/2,1/2), C_0 = 1 is an overshoot constant. So Theorem 1 already follows from Corollary 13 (N9).

**Proposition 22 and Theorem 2. OK.**
Series composition: x_f(Q) is the average of x_f(Q'), x_f(Q'') with the weights l_{Q'}/l_Q, l_{Q''}/l_Q, no other relation. Parallel composition: three equal values. Conversely x determines f, because each vertex except s, t becomes a common terminal exactly once. The Lipschitz constant is the maximum over the edges because the metric is a path metric. The lengths are arbitrary positive numbers (tested with ratios up to 1e33).

**Countable branching. OK.** Both inclusions are isometric (tested for K, b <= 4).

**Proposition 23. OK.** X is contained in H_X and H_X in V_d; restriction of functionals from V_d to H_X keeps G-nullity by (2.1).

**Proposition 24. ERROR in the definition, repaired by N1.**
The proof says that the product of the martingales with the final values Phi(.,w_2) and (B^1)^k is a martingale. For this the martingale int a dB must be the martingale E[Phi|Sigma_t]. The definition ("of the form a_0 + int_0^tau a_s dB_s with a predictable process a") allows integrands with int |a|^2 ds < inf only almost surely, and then the claim is false:
let t_1 be the first time with |B| = 1/2 and w = B_{t_1}. After t_1 one can choose a predictable a such that W = int a dB is a Brownian motion that runs through its whole time while B moves only by a small distance (time change). Stop W at the circle of radius 1/4 about conj(w); this happens almost surely. The final value Phi is bounded by 3/4 and of the form int_0^tau a dB. The exterior Poisson formula gives E[Phi | B_{t_1}] = conj(w) - (1/16)/w = (3/4) conj(w). Hence E[Phi B_tau] is close to (3/4)(1/4) = 3/16, not 0.
With E int |a|^2 ds < inf the stochastic integral is an L^2-martingale that is closed by the bounded variable Phi. So it is bounded, the product with B^k is a bounded local martingale (dB dB = 0), and the proof is right. The functions f(B^1,B^2), f in H^inf(D^2), satisfy the stronger condition.

## 5. The points of attack

1. *"All duals": is (L) inherited by biduals or ultraproducts?* Yes for biduals, with d replaced by d/4, see above. Ultraproducts are not used.
2. *Arbitrary Haar sets, infinite trees, the function 1.* No problem, see Theorem 1.
3. *Edge lengths that tend to 0 or are not comparable.* They give arbitrary p in (0,1); Theorem 21 allows them.
4. *Base point and completion.* Another base point gives an isometric space. Lip_0(V) = Lip_0(completion).
5. *Real and complex scalars.* The proofs are written for both. The coefficient (3.6) has the right phase.
6. *False consequences?* The method does not give the DPP of l_inf(l_2^n) (Remark 17: no common overshoot constant). It says nothing about Lip_0(M) for general M: grids are allowed in Corollary 16, but each grid has its own constant, and these constants are not bounded. There is no conflict with Hamad's Theorem 3: his compact set contains pieces with nonempty interior in spaces of growing dimension, and the completion of V has topological dimension 1.

## 6. Fixes (line numbers of version 2)

All old texts occur exactly once in version 2. `audit-note/fixes_v2.py` makes all replacements; the result compiles without warnings (19 pages).
**Status: all fixes N1-N18 of this section are entered in version 3** (N3, N5, N18 with small additions of the author, see Section 7b). Open: only N19.

### Open for version 3 (fairness, not mathematics)

**N19. Line 115 of version 3.** The new sentence says that the authors of [DKOS26] have checked the proofs, but it does not say the corresponding thing for the other two papers. A reader can think that these authors did not check their proofs. But [DJKOS26] says: "All proofs of the current version were written and verified by the authors", and [Ph26] says: "The author has carefully read the entire final manuscript".
Old: `write that they have checked them), and AI systems were also used for \cite{DJKOS26} and \cite{Ph26}.`
New: `write that they have checked them); AI systems were also used for \cite{DJKOS26}, where all proofs were written and verified by the authors, and for \cite{Ph26}, whose author has carefully read the entire manuscript.`

### Required

**N1. Line 650.**
Old: `with a constant $a_0$ and a predictable complex process $a$. Let $\mathcal Y$ be`
New: `with a constant $a_0$ and a predictable complex process $a$ such that $\bE\int_0^\tau|a_s|^2\,ds<\infty$. Let $\mathcal Y$ be`

**N2. Line 462, last sentence.**
Old: `and by Proposition~\ref{prop:L} these spaces do not have property (L) uniformly.`
New: `and by Proposition~\ref{prop:L}(iv) the finite $\ell_\infty$-sums of these spaces, which are again spaces $M(T,W)$ for forests of depth $1$, do not have property (L) uniformly.`

### Strongly recommended (fairness)

**N3. Line 113.** A part of Theorems 1 and 2 follows from Bourgain 1984. A reader who knows that paper will see it.
Old: `We did not find Theorems~\ref{thm:haar} and~\ref{thm:graphs} in the literature; our search was limited. The papers`
New: `We did not find Theorems~\ref{thm:haar} and~\ref{thm:graphs} in the literature; our search was limited. But a part of these theorems can be derived from the work of Bourgain \cite{Bo84b}. Let $\Delta=\{0,1\}^\N$ be the Cantor set with its natural probability, and let $C_\cA$ be the space of all $f\in C(\Delta)$ with $\int fh_I=0$ for all $I\in\cA$. If $Q\subset\Delta$ is the set of all points with given first coordinates, then $\one_Qf\in C_\cA$ for all $f\in C_\cA$ with $\int_Qf=0$. So for every $g\in C(\Delta)$ the operator $f\mapsto gf+C_\cA$ from $C_\cA$ to $C(\Delta)/C_\cA$ is compact, and therefore $C_\cA^*$ has the DPP \cite[Theorem~2.9]{Sa98}. By means of conditional expectations one gets the DPP of $L_1[0,1]/Y_\cA$. The DPP of $\cF(V)$ for the spaces $V$ in Corollary~\ref{cor:recursive} can be proved in the same way. We do not see how to get the DPP of the further duals by this method.` (new paragraph) `The papers`
New reference before [Wo79]: `\bibitem[Sa98]{Sa98} S.~Saccone, \emph{Tight uniform algebras}, in: Holomorphic Spaces (Berkeley, 1995), Math. Sci. Res. Inst. Publ. \textbf{33}, Cambridge Univ. Press, Cambridge, 1998, 135--154.`
Short version, if you do not want the argument in the introduction (then only the reference [Sa98] is added): `We did not find Theorems~\ref{thm:haar} and~\ref{thm:graphs} in the literature; our search was limited. The DPP of $L_1[0,1]/Y_\cA$ itself can also be derived from the work of Bourgain \cite{Bo84b}, because the corresponding space of continuous functions on the Cantor set is a strongly tight subspace \cite[Theorem~2.9]{Sa98}; we do not see how to get the DPP of its duals in this way. The papers`
Proof, for the author: (a) g = 1_Q: for f in C_A with int_Q f = 0 and I in A we have int 1_Q f h_I = 0 if I and Q are disjoint, if I is contained in Q, and if Q is a proper part of I (h_I is constant on Q). So the operator has rank <= 1 for g = 1_Q; such g span a dense subspace. (b) Let E = (L_1/Y_A)*. For e in E put L(e) = w*-lim E_K e in C_A**; E_K e is in C_A. Let j: L_1/Y_A -> C_A* be the canonical map. Then <L(e),j(x)> = lim <E_K e,x> = <e,x>. If x_n and e_n are weakly null, so are j(x_n) and L(e_n), and the DPP of C_A* gives <e_n,x_n> -> 0. (c) Graphs: the same with the space of all f in Lip_0(V) for which x_f extends continuously to the boundary of the tree, and with the extension operators of line 109 in place of E_K.

**N12. Line 100.**
Old: `So (L) implies the DPP of all duals, and it is enough to consider finite systems.`
New: `So (L) implies the DPP of all duals, and it is enough to consider finite systems. This step from a local property to all duals is not new: Bourgain \cite[Theorem~5]{Bo81} used ultraproducts to prove that all duals of Banach spaces with a certain local structure have the DPP.`
New reference before [Bo84a]: `\bibitem[Bo81]{Bo81} J.~Bourgain, \emph{On the Dunford--Pettis property}, Proc. Amer. Math. Soc. \textbf{81} (1981), no.~2, 265--272.`

**N5. Line 111.**
Old: `Corollary~\ref{cor:sums} and Theorem~\ref{thm:binary} give sufficient conditions of this kind.`
New: `For $X_n=\ell_1^n$ the sum has the DPP by a theorem of Bourgain \cite{Bo81}. Corollary~\ref{cor:sums} and Theorem~\ref{thm:binary} give sufficient conditions for some other classes of spaces; they do not answer the question in general.`

**N16. Line 702.** The remark on AI is attached to [DKOS26] only, and it omits that these authors write that they have checked the proofs. [Ha26], [Ph26] and [DJKOS26] also contain statements on the use of AI; according to its author the whole manuscript [Ha26] was generated by an AI system. Treat all in the same way; the simplest way is:
Old: `Preprint, not refereed; according to the authors the proofs were generated by an AI system.`
New: `Preprint, not refereed.`

### Recommended (clarity)

**N9. Line 593.** Theorem 1 then depends only on Section 4, the part that was also confirmed by the blind reconstruction.
Old: `By Theorem~\ref{thm:binary} the $\ell_\infty$-sum $\widetilde E$ of the spaces $E_K$ has property (L).`
New: `At every node the increments at the two children have the same modulus, so $C_0=1$ is an overshoot constant for all these trees. By Corollary~\ref{cor:sums} the $\ell_\infty$-sum $\widetilde E$ of the spaces $E_K$ has property (L).`

**N13. Line 650.**
Old: `The following proposition describes a purely probabilistic problem that would be sufficient.`
New: `The following proposition gives a purely probabilistic condition that is sufficient for the DPP of $H^\infty(\D^2)$.`

**N14. Line 676.** In the note the stakes lambda_i do not depend on J either. The difference is that the blind proof bets on all active labels, also on those in J.
Old: `It found complete proofs of both statements; in its proofs the stakes do not depend on $J$.`
New: `It found complete proofs of both statements; its proofs use one fixed mixture of bets on all active labels, which does not depend on $J$.`

**N17. Line 109.** [DKO21, Theorem 24] gives the exact constant 2n/3 + 7/9 + (2/9)4^{-n} for the diamond graphs.
Old: `\cite[proof of Theorem~6.5]{DKO20}, \cite[Theorem~16]{DKO21}. These spaces are`
New: `\cite[proof of Theorem~6.5]{DKO20}, \cite[Theorems~16 and~24]{DKO21}. These spaces are`

**N18. Line 459, last sentence.** The dimensions are right but have no proof or source. Add the proof or delete the sentence.
Old: `it is $\log4/\log2=2$ for the diamond graph and $\log6/\log4$ for the Laakso graph.`
New: `it is $\log4/\log2=2$ for the diamond graph and $\log6/\log4$ for the Laakso graph. Indeed, let $n$ be the number of edges of $\Gamma$. The $n^K$ copies of generation $K$ have diameter $L^{-K}$; this gives the upper bound $\log n/\log L$. Let $\mu$ be the probability on $\overline V$ that gives each of these copies the measure $n^{-K}$. By the Borel--Cantelli lemma, for these two graphs and for $\mu$-almost every $x$ the distance from $x$ to the end points of its copy of generation $K$ is at least $K^{-2}L^{-K}$ for all large $K$. Then the open ball with this radius about $x$ is contained in the copy and has measure at most $n^{-K}$. This gives the lower bound.`

**N8. Lines 679-680 (Provenance), only after N1 and N2 are entered.** Replace the two comment lines by:
New: `The same agent then checked the present text completely and in the same way; its corrections are included.`

### Optional

**N11. Line 561.** `We call such a pair a \emph{simple binary tree}.` -> `We call such a pair a \emph{simple binary tree}, also if $T$ is a forest.`
**N15. Line 66.** `have the Dunford--Pettis property for $d\ge2$?` -> `have the Dunford--Pettis property for $d\ge2$ and $k\ge1$?`

### Points of version 1 that version 2 has already settled

F1-F5 of `AUDIT-BETTING.md`; "new" only with a limited search (changes 1, 2, 4, 5, 8); Theorem 4 not claimed as new (change 6); Pham's space called "predual side" (change 8); Castillo-Gonzalez (change 8); scope of the blind reconstruction (changes 16, 17).

## 7. The 18 changes from version 1 to version 2

| Change | Result |
|---|---|
| 1, 2, 4, 5, 6 (wording) | OK |
| 3 (dual of L_1/Y_A; Haar support in A') | OK: take A = complement of A'. The integral of f is free |
| 7 (Lip_0(V) is not injective) | **OK**, see below |
| 8 (credits) | OK; Pham's Theorem 5.2 and Question 1(a) of Castillo-Gonzalez are quoted correctly; add N5 |
| 9 (Step 3 of Proposition 11) | OK: openings with b = 1 decrease abs(V) and do not change S; after (b) rule (a) cannot be applied because abs(V) <= 3 |
| 10-13 (orientation, base point) | OK |
| 14 (completion of V) | **OK**, see below; proof of the Hausdorff dimension: N18 |
| 15 (optional stopping) | OK |
| 16, 17 (Provenance) | OK; N14, N8 |
| 18 (references) | OK; Crossref confirms [CK15]: vol. 3 (2015), issue 1 |

**Change 7.** Let f be given on Gamma_K. On the part of V that replaces the edge e put f(v) = f(e^-) + x_f(e) d(e^-,v). Edges are oriented by the distance from s, so the slope of the extension is x_f(e) on every finer edge, and the value at e^+ is right. The metric is a path metric, so the Lipschitz constant does not change. The extension is linear, and restriction is a left inverse. So Lip_0(Gamma_K) is isometric to the range of a projection of norm 1.
The projection constants: diamond graphs >= (2n+1)/3 (DKO20, proof of Theorem 6.5, read; the exact value is in DKO21, Theorem 24); Laakso graphs >= (3n-5)/8 (DKO21, Theorem 16, read). The graphs are the same as in the note. An injective space is c-injective for some c, and this c would bound all these constants. For complex scalars take real parts. So Lip_0(V) is not injective.
Own check: linear programming gives 1.5 and 2.125 for D_1 and D_2; the formula in DKO21 gives the same numbers.

**Change 14.** Every vertex of V lies on a geodesic of length L^{-K} between the end points of its copy of generation K. So V is totally bounded. The map v -> (point of e with the distance d(e^-,v) from e^-) is 1-Lipschitz. Only e^- and e^+ are mapped to the end points. The preimage of an open star of a vertex u lies in the ball of radius L^{-K} about u, so its diameter is at most 2L^{-K}. These preimages form a finite open cover of order 2. So the dimension is at most 1. A sequence of directed paths gives the isometric copy of [0,1]. For L >= 2 the dimension is 1; for L = 1 V has two points.
The Hausdorff dimensions 2 and log 6/log 4 are right (proof in N18). For the diamond graph the natural measure is not Ahlfors regular: balls about vertices have a measure of order r, not r^2. So an argument for almost every point is needed for the lower bound. [CK15, Corollary 2.16] is about inverse systems of graphs with bounded degree; it is quoted correctly ("see also").

## 7b. The 16 changes from version 2 to version 3

My own word diff gives exactly the 16 changes of the list. The file compiles without warnings; the text of my PDF is identical with the text of the author's PDF. No label is undefined.
Word for word as in Section 6: N1, N2, N8, N9, N11, N12, N13, N14, N15, N16, N17. The other places:

- **N5, l. 111, citation [Bo81, Theorem 1]: right.** Theorem 1 there says that the l_inf-sum of countably many copies of L^1 has the DPP. The spaces l_1^n are ranges of projections of norm 1 on L^1, so the l_inf-sum of the l_1^n is complemented in it. Section 4, Remark 1 there even says that the two statements are equivalent. The text says correctly "by a theorem of Bourgain".
- **N3, l. 113: both additions are right.** Up to end points the dyadic interval of length 2^{-k} is the cylinder of the first k binary digits, so h_I is a continuous function on Delta with values in {-1,0,1}, and the measures agree. For g = 1_Q the kernel of f -> gf + C_A contains all f in C_A with int_Q f = 0, so the rank is at most 1; the functions 1_Q span a dense subspace of C(Delta), and g -> (f -> gf + C_A) is linear and continuous, so the operator is a norm limit of operators of finite rank. Theorem 2.9 of [Sa98] is stated for strongly tight subspaces of C(K), and "strongly tight" means just this compactness.
- **Sentence on AI systems, l. 115: true, but not balanced.** I compared it with the statements in the four papers. [Ha26]: "GPT-Astra 6.3 generated the entire manuscript, including the mathematical arguments, proofs and LaTeX source". [DKOS26]: "The proofs in this paper were generated by OpenAI's ChatGPT 6.0 Astra ... The authors have checked the mathematical correctness of results and proofs". [DJKOS26]: use of AI in exploratory work and for preliminary drafts; "All proofs of the current version were written and verified by the authors". [Ph26]: "developed in collaboration with several different AI models"; "The author has carefully read the entire final manuscript". See N19. ([Ma26] contains no statement on AI.)
- **N18, l. 461: right.** The added estimate: for the diamond graph the distance of a mu-random point from s is uniformly distributed on [0,1], so the measure is 2r for r <= 1/2. For the Laakso graph the base-4 digits of the distance are independent with the probabilities 1/6, 1/3, 1/3, 1/6, so {d(s,x) < 4^{-m}} has measure 6^{-m}, which is O(r). With r = K^{-2} the sum over K is finite, because the relative position in a part of generation K has again the law mu. So the vertices have measure 0, and mu is well defined although the parts have common end points. The mass distribution principle is used in its local form (mu(B(x,r)) <= c(x) r^s for almost every x and every s < log n/log L); this is standard.
- **[Sa98], l. 716-718:** the entry is right (editors, volume 33, 1998, pp. 135-154).
- The sentence of N8 on the audit (l. 680) is now true.

## 8. Computations (1 core)

| Script | What | Result |
|---|---|---|
| `check_structure.py` (1.4 s) | exact rational arithmetic: annihilator of the g_Q is M(T,W) for 300 random binary trees with p/(1-p) up to 1e6; forest to tree; E_K for 60 random sets A; Lip_0 of 200 random equal-path graphs with length ratios up to 1e33; Remark 18; countable branching; the operators of N3 have rank <= 1 | all passed |
| `check_embedding.c` (109 s) | Theorem 21 with random walks in place of Brownian motion, 12 trees, 1.2e7 paths, strategy of Section 3.3: max abs(Phi) = 2.5 (bound 11); the 44 conditions for W_Q = {0} hold within the statistical error (largest z-score 2.55). Controls: without the embedding the same rules give abs(Phi) = 26.6; truncation of S violates the conditions (z-score 913) | all passed |
| the same with a second generator and five more seeds (`check_embedding_seeds.txt`, 10 min) | together 274 conditions for W_Q = {0} | largest z-score 2.92, mean of z^2 1.19 (six runs between 0.74 and 1.53, so no sign of a bias); max abs(Phi) = 3.0 |
| `check_changes.py` (3 s) | change 7: extension keeps the Lipschitz constant (exact, 4 graphs), projection constants by linear programming; change 14: 1-Lipschitz map, diameters of the stars, summability for Borel-Cantelli | all passed |
| `fixes_v2.py` | makes the replacements of Section 6 | every old text occurs once |
| `check_blind.c` (157 s), `check_blind_window.py` (96 s) | the second proof (`BLIND-NOTE.md`), see Section 12.5 | all passed |
| `check_blind_constants.py` (1 s) | all inequalities between the constants in both reconstructions | all passed |

These are tests, not proofs.

## 9. Literature and fairness

- Title: neutral. Abstract: says that no case of the question is decided, that the proofs were generated by an AI system and that no human has checked them.
- Novelty: version 2 says "we did not find ... our search was limited" for Theorems 1 and 2, for the idea of the bets and for a probabilistic proof of Theorem 3. My own (limited) search found no earlier statement of Theorems 1 and 2. But see N3: the DPP of L_1/Y_A itself and of F(V) for recursive graphs follows from Bourgain 1984.
- Bourgain 1984 for the disc: clear credit in the abstract, in the title of Theorem 3 and in Section 1.4.
- Pham arXiv:2611.29017 (read): Theorem 5.2 is quoted correctly.
- Castillo-Gonzalez (read): Question 1(a) and the words "This is a difficult question" are quoted correctly.
- Bourgain, Proc. AMS 81 (1981) (read): Theorem 5 is the step "local structure implies the DPP of all duals", by ultraproducts. It is missing in the note (N12).
- Mason, Hamad, DKO20, DKO21, DKOS26, DJKOS26 (read): quoted correctly; the DPP does not occur in the last four.
- Forbidden sentences of `AUDIT-BETTING.md`, Section 9: none occurs in version 2.

## 10. If something is deleted

Nothing has to be deleted.

## 11. Verdict

**Version 3 (a841ebe5...): VALID.** Recommended change of wording: N19.
**Versions 1 and 2: VALID WITH MINOR FIXES** (required: N1, N2; for fairness: N3, N5, N12, N16; all entered in version 3).
**Final variant `other-read` (bf7f3807...): VALID**; recommended change of wording: N20 (Section 12.6).
**Second proof of Theorems 1 and 2 (`BLIND-NOTE.md`): VALID, complete and right** (Section 12).

## 12. The second proof of Theorems 1 and 2 (`BLIND-NOTE.md`)

Frozen copy: `audit-note/BLIND-NOTE.frozen.md`, sha256 7cf8ce8387624e2a5c2695ffe4865265f371f5d589e61aa7640571b748d2a402 (the file in the folder is still the same). Numbers in this section are those of that text.

**VERDICT: VALID. The proof is complete and right.** It proves Theorems 1 and 2 of the note in full generality: L_1/Y_A, F(V), Lip_0(V) and all further duals, arbitrary lengths of the edges, real and complex scalars.
I read it completely twice and derived every step myself. I found no gap and no error; no fix is needed.

### 12.1 Step by step

| Place | Result |
|---|---|
| 2.1, 2.2 (no uniformly complemented l_2^n) | right. 2.3 and 2.4 are comments; the proof does not use them |
| 3.1, (3.1) | right |
| 3.2, Theorem 1, real scalars | right. E[. given Sig_n] maps Y into Y_n, so E_n -> E is isometric, and E_n* is the annihilator of Y_n. The function 1: Lemma 4 |
| 3.3, Theorem 2, real scalars | right. Induction over the construction of the graph; the edges are the leaves. Series: root not in A, p = D_1/(D_1+D_2). Parallel: root in A, p = 1/2, c_root(f') = (f_1(t)-f_2(t))/D. In both cases the metric restricts to the metrics of the parts, Lip(f) is the maximum of the two constants, and the map is onto. Then McShane and change of the base point |
| 3.4, complex scalars | right. (E*)_r = (E_r)* by y -> Re y, and E_r is isomorphic to the sum of two copies of the real space |
| Lemma 1, (Q) implies the DPP | right, see 12.2 |
| Lemma 2 (unions), Lemma 3 (biduals), Lemma 4 (mean value 0) | right. (q2) is a finite system of norm inequalities for finite linear combinations with fixed coefficients, so it passes to the limits along ultrafilters |
| 5.1, (5.1)-(5.3) | right. b_I(lam) is the integral of 1_{I(t)=I} dB; the Ito isometry with E S < infinity and bounded sigma gives E[g b_I] = 0 for I in A |
| 5.2, (5.4), (5.5) | right. The floor al makes the number of phases of each envelope finite |
| Lemma 5, (5.6) | right. dR_i = (1/2) v_i dv_i^- where v_i > 2al; -al <= Psi_i <= abs(x_i), hence -1/8 <= Psi <= 1 |
| 5.4, (5.7)-(5.9) | right, see 12.2; C = 3 + 26*2 = 55 for every set J |
| Lemma 6 (last window) | right, see 12.2 |
| 5.6, (q2) | right. 26 exp(-8L/17) <= 26 exp(-2L/5) = eps/8; error eps/2 for good J'; bad J' cost at most 111 e' = eps/2 |
| 6, conclusion | right. Odd duals have (Q), hence the DPP; E and the even duals have the DPP because their duals have it |
| 7, comments | right as far as they are mathematics; numbers of (H1) confirmed: eps = 1/2 gives L = 15.08, n_0 = 8, eta = 1.8e-8 |

### 12.2 The delicate places

*Lemma 1.* The blocks come from Mazur's theorem in C(B_{X*}); t = y_k gives q_k <= 1/8. For each w in the countable set Z the functions J -> <g_J, w> have a weak* limit gamma_w in L_infinity(Pi). For almost every J the map w -> gamma_w(J) is linear over the rationals and bounded, so it is given by an element of X**, and gamma_{y_k}(J) -> 0. The lower bound uses only (q2) and the independence of J' and {k in J}: q_k(1-q_k)(a-b) >= (7/16) delta q_k. The upper bound is E[(#(J in F_l)+1) rho_l] <= 5^{1/2} (E rho_l^2)^{1/2} -> 0. No pointwise limit of the g_J is used.

*The offset u_J, (5.7).* kap lies in [3/4, 17/8]. The right side is Lipschitz in u_J, because chi is smooth with compact support and kap >= 3/4. So the pathwise equation has one solution, and it is adapted. For abs(u_J) >= 26 only the term -u_J dR/(1+Psi) is left, so abs(u_J) <= 26 for every J and every path. In the product rule there is no bracket, because all factors except M_J and Psi have finite variation; the terms of finite variation cancel exactly by (5.7). sigma_J vanishes at the nodes of A, because all a_i vanish there.

*Lemma 6.* The path is fixed, only J' is random. (a) z dz^- <= 2 dR. (b) Layer n costs the factor 2^n, but its summands are at most 2^-n. Low layers: Markov's inequality, probability at most 8 eta + 2^{n_0+4} eta L. High layers: W is divided into at most r_n = 1 + (2^{n+2}L+2)2^{n/2} intervals, and on each interval the exponential inequality gives exp(-2^{n/2}). The sum of the bounds is eta/4 + 1/4 + (4/112 + 3/16) < 1. n_0 depends only on L and e', and eta is chosen after n_0. So nothing depends on the depth, on N or on the p_I.

*Order of the limits.* Lemma 6 holds for every path, so the conditional expectation given the leaf may be taken afterwards. t_0 and W use the future of the path, but only in the estimate, not in the definition of G_J.

### 12.3 Differences from the note

The main ideas are the same (they were in the hint): finite form of the DPP, random set J, small stakes on active labels, Brownian motion for unbalanced splittings. The details are different:
- finite form (Q) with functions g_J for ALL subsets J and a condition on mean values of differences, in place of (L) with two moduli; so Lemmas 5, 7, 8 and Proposition 9 of the note are not needed;
- (Q) passes directly from the spaces E_n* to E*; the note goes through l_inf-sums and projections of norm 1;
- one fixed portfolio of bets on all active labels (also those in J), a continuous clock R, smooth cut-offs and an integral equation for the offset, in place of single bets that are opened and closed at stopping times; constant 55 in place of 11;
- the return to the space uses only the functions b_I, no space H_X.

### 12.4 What it confirms

- Completely: Theorem 1 and Theorem 2. On the way it proves again that Lip_0 of an equal-path graph is isometric to a space of a simple binary tree (first part of Proposition 22).
- With one more line (my remark): a finite l_inf-sum of spaces X(Tr,P,A) is again such a space (join the trees by free nodes), and the proof of Lemma 2, applied to l_1-sums of the preduals, shows that every l_inf-sum has (Q). So the text also gives the DPP of the l_inf-sums in Theorem 21, but not property (L) itself.
- Not touched: Theorems 3, 4, 12, 19, Remark 14, Corollary 16 for graphs that are not equal-path graphs, Propositions 23 and 24.
- It is a second proof, but not an independent discovery of the method, because the hint names the main ideas.

### 12.5 Tests (own scripts, 1 core)

- `check_blind.c`: random trees of depth 4 with p between 1/20 and 19/20, 14 labels, 6 sets J. The formula G_J = chi phi M_J + u_J(1+Psi) and the stochastic integral of sigma_J agree better and better for small steps: the largest difference along a path is 0.099, 0.028, 0.007 for the steps 1/100, 1/400, 1/1600 (mean over 40 paths). All bounds hold. The 185 conditions E[G given I+] = E[G given I-], I in A, hold within the statistical error (largest z-score 2.58, mean of z^2 1.01); without the correction they fail (z-score 505).
- `check_blind_window.py`: the same construction along paths with up to 20000 turnovers of the active labels. On average each J' has 1.7 to 4.1 turnovers with Z > 2 before the end. The error in (q2) is 0.018, 0.0015, 0.0006 for eta = 0.3, 0.1, 0.05. Without the clock a fraction 0.38, 0.14, 0.11 of the sets J' keeps an offset above 0.5. An adversarial J pushes the offset to 25.97 and abs(G_J) to 49.3; the bounds are 26 and 55. So the cut-off chi is really needed, and it works.

These are tests, not proofs.

### 12.6 The final text of the note (author's folder `final/`, 20:38 machine clock)

The six variants differ from version 3 only in lines 115, 674, 678 and 680 (own word diff). N19 is entered word for word. No statement, proof or number is changed.

**Which variant is right: `other-read`.** The two reconstructions carry different agent numbers in their first lines: `BLIND-BETTING.md` bc-ec1c17d9..., `BLIND-NOTE.md` bc-f57dac88.... The second text calls itself "third task"; the first two tasks of that agent were on other problems (`scout-dispersive/P181/BLIND-C-2.md`, `scout-dispersive/P178-P181-EXT/BLIND-N.md`, "second task"). And I have read the second proof.
Frozen: `audit-note/NOTE-v4-other-read.frozen.tex`, sha256 bf7f38078d503433134202c162386214dd685258c6115469ae517ee88d58f613; pdf f429f1b604e6331a741160e71ada47aa405b5dd67d435a40385deef6267e23fa (19 pages; my own compilation gives the same text and no warnings).
**Verdict: VALID.** All sentences of the Provenance are true, with one small exception:

**N20. Line 678 (exactness, not mathematics).** (a) The task that the second agent received also contained a list of points to be checked. This list gives more information than the paragraph with the ideas: the l_inf-sum of the spaces l_2^n as a test, the question which property of scalar martingales with at most two children per node is used, and the demand of one constant for ALL random sets J. So "only" is not quite exact. (b) The text says that the first agent "found complete proofs". This rested on the report of that agent; I know of no other check. I have now read these proofs, too, and they are complete (Section 12.7).
Old: `the two statements and one paragraph that names the main ideas of the proof; it did not see the text. This second proof was read by the auditor (see below), who found it complete.`
New: `the two statements, one paragraph that names the main ideas of the proof, and a list of points to be checked; it did not see the text. The auditor (see below) read both reconstructions line by line and found them complete and correct.`
The old text occurs once in the variant `other-read`; with N20 the file compiles without warnings (19 pages; sha256 of the tex file: 5e85d03be8fafec6e91243866e262eec4c84b1e05d4f6b887adae55ffb726c36). This file is ready as `audit-note/NOTE-v4-other-read-N20.proposed.tex` (and pdf).
The same in `SHEET-TEXT.md`, last sentence of the second remark (the rest of this remark is true):
Old: `another AI agent that saw only the statements and a paragraph with the main ideas proved the two theorems again.`
New: `another AI agent that was given the statements and the main ideas, but not the proof, proved the two theorems again.`

### 12.7 The first reconstruction (`BLIND-BETTING.md`)

It was not part of my task, but the note mentions it. Frozen copy: `audit-note/BLIND-BETTING.frozen.md`, sha256 13cd0b10da26fb23c9e02f505e3d4c48d6d8a39e486e284eb3b3eee69f056b60.
**VERDICT: VALID. Both proofs are complete and right**: (A) the l_inf-sum of spaces M(T_a,W_a) with a common overshoot constant has the DPP; (B) Lip_0(V) has the DPP for the recursive graphs of Corollary 16. Real and complex scalars. I read the text completely once and derived every step.

- 3.1: (3.1), (3.2) and all other inequalities between the constants hold (exact fractions, C_0 = 1, 3/2, 7, 1000 and eta = 1, 1/3, 1/1000).
- 3.2: (3.3)-(3.7) and Lemma 1 are right. The gain of a finished period has real part at least d_l/2, for any number of steps. The mixture Y of the bets does not depend on J.
- 3.3, 3.4: Lemma 2 is right. At a follow-node abs(F) <= 4 + 8 xi <= 4.5, at an exit abs(F) <= 4.5 + C_0(4+xi) <= 9 C_0, at a return-node abs(F) <= 10 C_0. At each node one element of W_Q is used for all children, so F_J is in M(T,W).
- 3.5, 3.6: Lemmas 3 and 4 are right. The last part of a branch and the sets R_l do not depend on J, so the bad event has probability at most kap. The final bound is 4 xi + (C+2) kap < eta.
- 4: Propositions 2 and 3 are right. Mazur's theorem is used twice, for the abs(x_n) on B_{X*} and for the functions (J,Psi) -> Psi(y_{i_l}) on the product of the groups with B_{X**}; 3b/4 - b/4 > b/4 is the contradiction.
- 5: (B) is right: h(v_j) = j/L, W = {Sg : g(s) = g(t) = 0}, Lip_0(V_k) = M(T_k,W) isometrically, Lip_0(V) is norm-one complemented in the l_inf-sum.
- 7(a), a by-product: the finite form passes to ultraproducts and to norm-one complemented subspaces, so all duals of these spaces and F(V) have the DPP. This is right, too.
