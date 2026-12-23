# AUDIT, target P035: structure of the biduals of C^(k)(T^d), A(D^d), A(B_d) and the Dunford-Pettis property (DPP)

Audited text: `audit/CONSTRUCTOR-frozen-1630.md`, sha256 53721580ebc25f5f451f412841fd5a376c601ff2eee06eaf635b3745cea6e463 (identical with `CONSTRUCTOR.md`).
Also covered: `CONSTRUCTOR-v2.md` (sha256 ed72471b896e2a85f64b0c556ec3ab0bc96f50a740da0870870163bd7f5ad7d7) and `SHEET-TEXT.md` (sha256 8904e86f7c294d8cea868f69697fdf7b00b04be536ba8dfec404cfbb05606824), see Section 6.
Auditor: independent of the author; no earlier part in P035. `LOG.md` was read only after the first verdict had been sent.
State: FINAL, 22 Dec 2026. First verdict about 16:52 UTC, after two complete readings. Afterwards: a third complete reading (of version 2), the comparison with `LOG.md` (Section 8), more literature checks. The verdict did not change.

## 0. Result in short

- MATHEMATICS: the Theorem (A), (B), (C) and the Corollary are correct. Every step was derived again. No gap was found.
- NOVELTY: the three decompositions are NOT new. They are the adjoints of known descriptions of the dual spaces:
  (A) Bourgain, the paper of the sheet itself, Section 5, Remark 2 (announced there without proof); (B) Bourgain, Asterisque 131 (1985), Lemma 24; (C) Gamelin-Kislyakov, ESI preprint 710, Theorem 4.3, and Davidson-Hartz (2023), Theorem 5.1.
- The equivalences for the DPP were not found stated anywhere. They are a soft consequence of the known decompositions.
- No case d >= 2 of the question is decided. The text says so correctly.
- VERDICT: VALID WITH MINOR FIXES. All required fixes concern the statements about the literature (Section 6 below). Version 2 of the text carries out the two main ones.

## 1. Claim as stated

d >= 1, k >= 1.
(A) C^(k)(T^d)^** is isomorphic to W^{k,inf}(T^d) (+) Z, Z complemented in a space L^inf(Omega; C^q).
(B) A(D^d)^** is isometric to the l_inf-sum over all V in {1,...,d} of H^inf(D^{d-|V|}; L_V), L_V a commutative von Neumann algebra.
(C) A(B_d)^** is isometric to H^inf(B_d) (+)_inf L, L a commutative von Neumann algebra.
Corollary: C^(k)(T^d)^**, A(D^d)^**, A(B_d)^** have the DPP if and only if W^{k,inf}(T^d), H^inf(D^d), H^inf(B_d), respectively, have it.

## 2. Does it answer the sheet's question?

| Sheet P035 | Text |
|---|---|
| "at this point it is not clear how they can be localized in order to show DPP of the bidual spaces" (Bourgain, p. 245) | The bidual question is equivalent to the same question for H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d). |
| "DPP of the biduals, and weak completeness of the duals, of ball/polydisc algebras and smooth-function spaces" | First part: reduction, no answer. Second part (settled earlier by others): not treated. |
| "What remains: DPP of the biduals; DPP of W^{1,1}(R^n), n >= 2" | The first remains open. The second is not touched by the text. |

So the answer is NO. The text is a reduction, not a partial answer. One item of the sheet can be sharpened: the quoted question of Saccone (1998), whether H^inf(B_n) has the DPP, is not only "closely related" to the bidual question for A(B_n); by (C) it is
the same question. (He asks for the Pelczynski property as well; that part is not concerned.)

Outside the audited text: for W^{1,1} a negative answer has been ANNOUNCED for d >= 2 (Kazaniecki, Nazarov, Wojciechowski; seminar talk of 24 September 2026, quoted in J. Pham, arXiv:2611.29017, Section 7.2; `LOG.md` 16:44 says "Section 6"). I read the quotation; no proof was seen.

## 3. Step-by-step check

| No. | Step | Result | Comment |
|---|---|---|---|
| 1 | Section 2: N(S) as an l_inf-sum; X^** = weak* closure of X; A^** is a subalgebra | OK | Separate weak* continuity of the product is enough; the two limits are taken one after the other. |
| 2 | Fact 1 | OK | 1_g Z = Z cap 1_g N is weak* closed. The maximum is attained because sum 2^{-n}\|f_n\|^2 is in Z_g. |
| 3 | Fact 2 | OK | {F : F N in B} is weak* closed and an ideal; F = F.1 gives eN in B. |
| 4 | Permanence of the DPP | OK | Used: complemented subspaces, isomorphic spaces, finite sums, C(K). Quotients are never used. |
| 5 | Section 3, Step 1 | OK | R is a pairing with delta_x, so it is well defined and weak* continuous. A bounded net of C^(k) lies in a compact set of C^(k-1) and has only one cluster point. Needs k >= 1, which is assumed. |
| 6 | Section 3, Step 2 (Z is an N-module) | OK | The components with \|a\| < k are uniform limits and vanish on Z; the Leibniz terms of lower order tend to 0 uniformly. |
| 7 | Section 3, Step 3 | OK | The commutant of L^inf(mu) on L^2(mu; C^q) consists of matrix functions. The Egorov argument is correct. The same proof works for real scalars with R^q. |
| 8 | Section 4: bound for k_z | OK | \|zeta-z\|^2 <= 2\|1-<z,zeta>\|, so even the constant sqrt(2) is possible. |
| 9 | (4.1) | OK | For \|z\| < 1: \|1-<z/\|z\|,zeta>\| < t + (1-\|z\|) < 2t. For t >= 1/2 take C >= 2^d. d = 1 is an arc. |
| 10 | {k_z} compact in L^1(sigma) | OK | Uniform integrability plus convergence a.e. (Vitali). |
| 11 | h in A, h = conj(zeta_j) f + Ef on S | OK | The formula holds in the open ball; its right side is continuous up to the sphere. |
| 12 | conj(zeta_j) Z in Z | OK | The Poisson kernels are dense in L^1(sigma): a bounded g orthogonal to all of them has Poisson integral 0. A bounded net that converges pointwise on L^1 converges uniformly on compact sets. |
| 13 | A^** = eN (+) (1-e)A^**, isometry onto H^inf(B_d) | OK | Injective contraction with a contractive right inverse. |
| 14 | 5.1: N_V as a subalgebra of N_U | OK | The bidual of an injective *-homomorphism is an injective weak* continuous *-homomorphism. |
| 15 | (5.1) | OK | Monomials suffice; both factors e_V g, e_{V'} g' are in the algebra A_U^**. |
| 16 | (5.2) | OK | The argument with atoms is correct. (5.1) is needed: without it two different maximal sets V could lie over one atom. (The reverse of (5.1) is false and is not used: test measure 6 in Section 4 lies under e_{12}, but not under e_1 or e_2.) |
| 17 | 5.2: Phi_z | OK | Multiplicative on A_U^** only; the text uses it only there. |
| 18 | (5.3) | OK | e_{V'} and conj(zeta_i) e_{V'} are in A_U^**. An idempotent of norm < 1 in a commutative C*-algebra is 0. |
| 19 | (5.4) | OK | Montel. |
| 20 | Proposition 5.3 | OK | (a), (b) clear. (c): conj(zeta_i)(F - Psi F) is in A_U^** because this holds for polynomials; the induction is used for the same V and U' = U minus {i}; every V' in U that contains V strictly either lies in U' or contains i, so Q_V^U is a multiple of Q_V^{U'}. End: e <= e_U and Q e_U = 0 give e = 0. |
| 21 | 5.4: norm of G^r, surjectivity | OK | chi(G^r) = omega(G(rw)) with \|w_i\| = 1; the series converge in norm. Q_V G^r is in A^** since G_a is in e_V N_V, which lies in A_V^**. |
| 22 | Lemma 5.5 | OK | The averages converge even uniformly. Limits along an ultrafilter of uniformly bounded analytic functions are analytic. |
| 23 | Lemma 5.6 | OK | Only the metrizability of the ball of X is used. The ultrafilters may be principal. E r f_n = f_n is exact. |
| 24 | Lemma 5.7 | OK | \|\|ST - id\|\| <= 8/31. The bound 16 is generous (true supremum about 2.26). |
| 25 | 5.8 | OK | 1 <= m <= d-1, so m+1 <= d. All spaces used are complemented subspaces of H^inf(D^d). |
| 26 | Section 1, "(A) and (B) were not found in the sources that could be reached" | ERROR (credit) | Both are in papers of Bourgain, see Section 5. (A) is announced in the paper of the sheet itself. |
| 27 | Section 6, "Not claimed: priority. ... it is possible that a version of (B) is known" | ERROR (credit) | It IS known, and the source is not the one suspected there. |

### Answers to the nine points of the assignment

1. Facts 1, 2: correct (2, 3 above). 2. (5.1)-(5.3): correct (14-18). 3. Induction in 5.3(c): correct (20); test for d = 2 in Section 4. 4. 5.4: correct (21). 5. 5.5-5.7: correct (22-24). 6. Section 4: correct, also for |z| < 1 and d = 1 (8-13).
7. Section 3: correct for real and complex scalars (5-7). 8. Permanence properties: all true; no quotients. 9. Hidden trap: yes, but only in the novelty; the decompositions are known (Section 5).

## 4. Computations rerun

The text has no computations. I wrote `audit/check_constants_and_measures.py` (output: `audit/check_constants_and_measures.txt`; one core, 25 seconds). All checks passed:
- (4.1): the quotient sigma{...}/t^d stays below 1.5 for d = 1, ..., 4 on a grid of |z| <= 1 and t.
- z -> k_z is continuous into L^1(sigma) at a boundary point, radially and along the sphere (d = 1, 2); the bound with sqrt(2) holds.
- 5.7, L = 32: sup of sum |e_j| is 2.258 (text: 16), row sums of |ST-id| are 0.243 (text: 8/31 = 0.258).
- 5.3(c) and 5.4 on random polynomials.

Test of (B) for d = 2 with concrete measures (exact, by hand):

| No. | Measure nu on T^2 | Belongs to | Component of A(D^2)^** in L^inf(nu) |
|---|---|---|---|
| 1 | m x m | V = empty | H^inf(D^2) |
| 2 | m x delta_1 | V = {2} | H^inf(D) |
| 3 | delta_1 x m | V = {1} | H^inf(D) |
| 4 | m x mu, mu singular | V = {2} | H^inf(D; L^inf(mu)) |
| 5 | mu_1 x mu_2, both singular | V = {1,2} | L^inf(nu) |
| 6 | image of m on the graph {(zeta, conj zeta)} | V = {1,2} | L^inf(nu): the graph is a peak set (peak function (1+z_1 z_2)/2) and an interpolation set. Both marginals are m, so e_{12} is not below e_1 or e_2. |
| 7 | image of m on the diagonal {(zeta, zeta)} | V = empty | zeta dnu annihilates A(D^2). nu is singular to m x m, but the component of F is determined by F on D^2 (the function F(z,z)). |

This agrees with the decomposition of Cole (d = 2): the four bands N_0, N_1, N_2, N_3 of Hedenmalm (1990), Theorem 2.2, are the bands of Q_empty, Q_{1}, Q_{2}, Q_{12}.

## 5. Literature check

"Read" means: read by me at the cited place (scan, text or web text).

(A) SMOOTH FUNCTIONS: known, announced in dual form.
- J. Bourgain, Studia Math. 77 (1984), p. 253, Section 5, Remark 2 (read): "It can be shown (by adaptation of G. M. Henkin's method [6], [7]) that the dual of C^(k)(Pi^d) has the form S (+) L, where S is some separable space and L is an L^1(mu)-space (details will appear elsewhere)."
  The remark goes on: "The reader will find a description of A(D^2)^* in [2]" ([2] = Bourgain, Non-isomorphism of the polydisc algebras in dimension two and three, preprint). The sheet P035 quotes the FIRST sentence of this same remark. So whoever reads on in the
  paper of the sheet finds (A) in dual form and a pointer to (B) for d = 2.
  The adjoint is C^(k)(T^d)^** = S^* (+) L^inf-space. The remark does not say that S^* = W^{k,inf}(T^d). No published proof was found. Places where one could be, both NOT seen: Bourgain, Bull. Soc. Math. Belg. Ser. B 35 (1983), 111-118;
  A. Pelczynski and M. Wojciechowski, Sobolev spaces, Handbook of the Geometry of Banach Spaces II (2003), Chapter 32. So do not write that the proof in the text is the first one.
- Lemma 7 there is the module property of Step 2 for weakly null sequences.
- S. F. Saccone, J. Funct. Anal. 148 (1997), 86-116 (read): the dual of a tight subspace of C(K), K metric, is the direct sum of a separable space and an L^1-space. C^(k) is not mentioned.
What the text adds: a complete short proof and the identification of the first summand of the bidual.

(B) POLYDISC: known up to isomorphism.
- J. Bourgain, Some results on the bidisc algebra, Asterisque 131 (1985), 279-298, Section 5 (scan read, pp. 290-297). Lemma 24, p. 296: "A(D^d)^* identifies with the direct sum (+)_{S in {1,...,d}} (Q_S (x) B_{S^c}) where Q_S = i_S^*(L^1(theta_i | i in S))
  and i_S : A(theta_i | i in S) -> C(theta_i | i in S) the embedding" ((x) = projective tensor product). B_V is the band of the measures on T^V that are singular to every measure in A(D^V)^perp (p. 295).
  This band is e_V M(T^V), and (Q_S (x) B_V)^* = L(B_V, H^inf(D^S)) = H^inf(D^S; L_V) for V = S^c. So the adjoint of Lemma 24 is (B), with the same pieces. Bourgain states a direct sum, not an isometric one.
  The proof is complete there; p. 279: "The material of the last section was not published earlier and appears here in detail."
  Proposition 15, p. 290, is the short form: A(D^d)^* is isomorphic to i^*(L^1(T^d)) (+) (A(D^{d-1}) (x)^v C(T))^* and to the d-fold projective tensor product of A(D)^*. Its adjoint: A(D^d)^** is isomorphic to H^inf(D^d) (+) C(T; A(D^{d-1}))^**.
- Case d = 2: B. Cole (unpublished); O. B. Bekken, Rational approximation on product sets, Trans. AMS 191 (1974), 301-316, Theorem 1 (introduction read: orthogonal measures for R(K_1 x K_2); "Such a decomposition theorem has been obtained by B. Cole (unpublished) for the bidisc algebra"); H. Hedenmalm, Ark. Mat. 28 (1990), 111-117, Theorem 2.2 (read).
- d >= 3: M. Kosiek, Ann. Polon. Math. 44 (1984), 309-315 (read): the bands of the measures on T^d whose image on T^V is singular to A(D^V)^perp, i.e. the bands of the e_V. Lemma 1: they are reducing (this gives isometric l_1-sums in the dual).
  Propositions 1, 2: a measure is an A-measure if it is singular to all of these bands, and every A-measure lies in the band generated by the representing measures.
- M. Kosiek and K. Rudol, J. Function Spaces 2014, Art. 364271 (read): the summand H^inf (V empty). B. J. Cole and T. W. Gamelin, Ann. Inst. Fourier 35 (1985), 149-189 (read), p. 171: A^** = H^inf(B) (+) L^inf(S), S the band of the measures singular to A^perp
  (written there for T-invariant algebras; the argument is general). This is the summand V = {1,...,d}. There is no statement on A(D^d)^** for finite d >= 2.
What the text adds: the isometric form, a self-contained proof without peak sets, and the bidual formulation. The isometric form is a small step from there: the Q_V are in A^**, so the bands Q_V M(T^d) are reducing and
A(D^d)^* is isometrically the l_1-sum of their images; by Lemma 23 the image of Q_V M(T^d) is the image of Bourgain's space X_S, S = V^c; for one V the isometry is the norm estimate for G^r in 5.4 of the text.

(C) BALL: known, also in the bidual form.
- T. W. Gamelin and S. V. Kislyakov, Uniform algebras as Banach spaces, ESI preprint 710 (1999), printed in Handbook of the Geometry of Banach Spaces I (2001), 671-706; Theorem 4.3 (preprint read; the numbering of the printed version was not checked): for a class of domains that contains the strictly pseudoconvex domains with smooth boundary,
  the bidual of A(D) "is isometrically isomorphic to the direct sum of" H^inf(D) and an L^inf-space. It is based on B. J. Cole and T. W. Gamelin, J. Funct. Anal. 46 (1982), 158-220 (NOT seen).
  The idea of proof given there (p. 16: a net in A(D) that tends to 0 on D, a compact solution operator, then g F is again in the bidual) is also the idea of Section 4 of the text, with the Cauchy kernel of the ball instead of the d-bar problem.
- K. R. Davidson and M. Hartz, J. Eur. Math. Soc. 25 (2023), 2391-2434, Theorem 5.1 (arXiv:2003.14341, read): A(H)^** = Mult(H) (+)_inf W_s, W_s a commutative von Neumann algebra, completely isometrically. The Hardy space on the ball gives exactly (C).
- Dual form, called classical there and in R. Clouatre - K. R. Davidson, arXiv:1504.00665, Theorem 2.4 (read): A(B_d)^* = H^inf(B_d)_* (+)_1 TS. Sources named: Henkin, Valskii, Cole-Range, Glicksberg-Koenig-Seever; W. Rudin, Function Theory in the Unit Ball of C^n, Chapter 9 (NOT seen).
What the text adds: a short self-contained proof. Nothing in the statement is new.

COROLLARY (equivalences for the DPP): not found in any source (limited search). For (A) and (C) it is immediate from the decomposition. For (B) it needs Lemmas 5.5-5.7; these are standard in type (interpolation in one extra variable; compare Wojtaszczyk's theorem A(D^j) = c_0(A(D^j)),
used by Bourgain on p. 297). It should be called an observation.
Openness of H^inf(B_n): Saccone, MSRI Publ. 33 (1998), p. 146 (quoted on the sheet). Also H. Keshavarzi, arXiv:2010.06938 (2020/2022; read): "we do not know whether H^inf(B_n) is a GDP space or not" (GDP = Grothendieck and Dunford-Pettis). No later decision was found.
Recent preprints in the folder (F. Mason, arXiv:2609.28842; S. Hamad, hexagon:2612.02454, 2612.05109, 2612.05193, 2612.05198): none states the reduction or decides a case.

NOTE: `NOTE.md`, Section 1, in its version of 16:35 UTC already contains the credits to Bourgain for (A) and (B). My check was made independently and agrees with it. `CONSTRUCTOR.md` still has the old sentences; `CONSTRUCTOR-v2.md` has new ones (Section 6).

### Credit wordings

(A) "This is the bidual form of a decomposition announced by Bourgain [Studia Math. 77 (1984), Section 5, Remark 2]: C^(k)(T^d)^* = S (+) L with S separable and L an L^1(mu)-space. We give a proof and identify the summand S^* with W^{k,inf}(T^d)."
(B) "Up to isomorphism this is the adjoint of Lemma 24 in Bourgain [Asterisque 131 (1985), 279-298]; for d = 2 it goes back to B. Cole, see Bekken [Trans. AMS 191 (1974), 301-316], and for the bands in dimension d see Kosiek [Ann. Polon. Math. 44 (1984), 309-315]. We give a direct proof in the
bidual, which also shows that the sum is isometric."
(C) "This is known: Gamelin-Kislyakov [ESI preprint 710 (1999), Theorem 4.3; Handbook of the Geometry of Banach Spaces I (2001)], after Cole-Gamelin [J. Funct. Anal. 46 (1982)]; Davidson-Hartz [J. Eur. Math. Soc. 25 (2023), Theorem 5.1]. We include a short proof for the ball."
Corollary: "We did not find the following observation in the literature."

## 6. Verdict

VALID WITH MINOR FIXES. The mathematics is valid and complete. The fixes:

1. (required) Section 1: delete "(A) and (B) were not found in the sources that could be reached". Put the credit wordings of Section 5 there.
2. (required) Section 6: replace "Not claimed: priority. ... it is possible that a version of (B) is known" by: "The decompositions are known: (A) Bourgain 1984 (announced), (B) Bourgain 1985, Lemma 24 (up to isomorphism), (C) Gamelin-Kislyakov 2001, Davidson-Hartz 2023."
3. (required for (C)) cite "Theorem 4.3" of the preprint, not only "Section 4", and Davidson-Hartz, Theorem 5.1.
4. (optional) Z in (A) is itself isomorphic to an L^inf-space: choose a measurable orthonormal basis of the range of P_g(w) on the sets where its rank is constant.
5. (optional) constants: sqrt(2) in Section 4; in 5.7 at most 2 + 2 + 8/31 < 4.3 by a one-line estimate instead of 16 (computed supremum: 2.258).

VERSION 2 (`CONSTRUCTOR-v2.md`). The diff against the frozen text consists of the header, the credit paragraph of Section 1 and the last paragraph of Section 6. Theorem, Corollary and all proofs are unchanged, so the verdict on the mathematics carries over. The new credit sentences
for (A) and (B) are correct; fixes 1 and 2 are done. Fix 3 is still open: "ESI preprint 710, Section 4" should read "Theorem 4.3 (for the ball this is exactly (C))", and Davidson-Hartz (2023), Theorem 5.1, is to be added. With this change version 2 is VALID without conditions.

`SHEET-TEXT.md`. All statements in it are correct. Three changes are required:
 (i) "Henkin (ball)" -> "Gamelin-Kislyakov, ESI preprint 710 (1999), Theorem 4.3, after Henkin and Cole-Gamelin (ball)". Henkin's theorem is about measures; the statement on the bidual is the one of Gamelin and Kislyakov.
 (ii) It is written for "Our progress" and opens with "We reduced the question on the biduals to concrete spaces". The decompositions are known, so this must be a REMARK: "The question on the biduals can be reduced to concrete spaces by known decompositions." The credits must stay in the same item.
 (iii) The replacement for [AUDIT] has to follow the wording of the other sheets: "AI-generated proof, audited by another AI agent, who found no gap; not refereed, not checked by a human".
 Optional: "Consequently" -> "From this one obtains (for the polydisc with an interpolation argument in one more variable)", because for A(D^d) the equivalence needs 5.5-5.7.

Three most serious issues: (1) (B) is Bourgain's Lemma 24 of 1985 in bidual form; (2) (A) is announced in the paper of the sheet itself, and the text says that it was not found; (3) (C) is published in exactly this form. None of them concerns the correctness.

### Accepted public sentence for the sheet P035

Label: "Remark: reduction, no case decided".
> The question on the biduals can be reduced to concrete spaces: C^(k)(T^d)^**, A(D^d)^** and A(B_d)^** have the DPP if and only if W^{k,inf}(T^d), H^inf(D^d) and H^inf(B_d), respectively, have it. In each case the bidual is the direct sum of this space and of summands that have the DPP whenever this space has it.
> These decompositions are known, the first two in dual form: for C^(k)(T^d) announced by Bourgain in the paper above (Section 5, Remark 2); for A(D^d) Bourgain, Asterisque 131 (1985), Lemma 24; for A(B_d) Gamelin and Kislyakov, ESI preprint 710 (1999), Theorem 4.3.
> So the question of Saccone quoted above, whether H^inf(B_n) has the DPP, is equivalent to the bidual question for A(B_n). No case d >= 2 is decided. Our proof of the equivalences is AI-generated and was audited by another AI agent; it is not refereed, and no human has checked it.

LaTeX (test compilation with the preamble of the sheet: no error, no overfull line):
```latex
\item \emph{Remark (reduction, no case decided).} The question on the biduals can be reduced to concrete spaces: \(C^{(k)}(\T^d)^{**}\), \(A(\mathbb{D}^d)^{**}\) and \(A(B_d)^{**}\) have the DPP if and only if \(W^{k,\infty}(\T^d)\), \(H^\infty(\mathbb{D}^d)\) and \(H^\infty(B_d)\), respectively, have it. In each case the bidual is the direct sum of this space and of summands that have the DPP whenever this space has it. These decompositions are known, the first two in dual form: for \(C^{(k)}(\T^d)\) announced by Bourgain in the paper above (Section~5, Remark~2); for \(A(\mathbb{D}^d)\) J.~Bourgain, ``Some results on the bidisc algebra'', Ast\'erisque 131 (1985), 279--298, Lemma~24; for \(A(B_d)\) T.~W.~Gamelin and S.~V.~Kislyakov, ``Uniform algebras as Banach spaces'', ESI preprint 710 (1999), Theorem~4.3. So the question of Saccone quoted above, whether \(H^\infty(B_n)\) has the DPP, is equivalent to the bidual question for \(A(B_n)\). No case \(d\ge2\) is decided. Our proof of the equivalences is AI-generated and was audited by another AI agent; it is not refereed, and no human has checked it.
```
Place: Section 2 of the sheet, directly after the item "DPP of the biduals" with Saccone's quotation. "Our progress: No progress yet" should stay as it is, or it may only point to this remark.

### Sentences that must not be used

- "New structure theorem", "we determine the biduals", "we describe the biduals of A(D^d) for the first time".
- "(A) and (B) were not found in the literature", "possibly known".
- "We reduced the question ..." as an item of progress without the names of Bourgain, Gamelin and Kislyakov in the same item.
- "Partial answer", "progress on the DPP of the biduals", "the singular part has been settled" without the words "known decomposition" and "no case decided".
- "Independently verified", "checked" or "proved" without the words AI-generated, audited by AI, not refereed.
- Any statement that H^inf(D^d), H^inf(B_d) or W^{k,inf}(T^d), d >= 2, has or fails the DPP.
- (A) or (B) without the name of Bourgain; (C) as our result.
- "Bourgain proved that C^(k)(T^d)^* = S (+) L": he announced it; a proof was not found by us.

## 7. Observation outside the claim (derived by the auditor; not audited; not for publication without a check of its own)

The projection of Step 3 is weak* continuous. So the proof of (A) gives more than is stated, namely Bourgain's Remark 2 itself with S identified.
Put (Pi G) = P (G_a)_{|a| = k} for G in X^**, X = C^(k)(T^d). Since P N^q = Z lies in X^**, Pi is a projection of X^** onto Z. It is weak* continuous, because the entries of P are in N. So Pi = (Pi_*)^* with a projection Pi_* of X^*, and
ker Pi_* = {l : l = 0 on Z} = S, the closed linear span of the point evaluations delta_x (Hahn-Banach, because Z = {G : <G, delta_x> = 0 for all x}). So X^* = S (+) L with S separable, S^* = X^**/Z = W^{k,inf}(T^d), and L^* = Z.
(L is isomorphic to an L^1-space: use measurable orthonormal bases as in fix 4.) By the main result of Bourgain's paper (abstract and p. 245) the space X^* has the DPP. Hence S, the natural predual of W^{k,inf}(T^d), has the DPP. For k = 1, S is isomorphic to the direct sum of the scalars and the Lipschitz-free space F(T^d). So Bourgain's paper of 1984 contains the DPP of F(T^d), and with
P. L. Kaufmann's isomorphism between F(M) and F(R^d) for compact d-dimensional Riemannian manifolds M (Studia Math. 226 (2015), 213-227, Theorem 3.7, read) Theorem 1 of F. Mason (arXiv:2609.28842, September 2026): F(R^d) has the DPP. The question of the sheet is the next one: the DPP of the DUAL
W^{1,inf}(T^d) of this space. (`LOG.md`, 06:50, has the same remark in one line, without the argument.)

## 8. Comparison with LOG.md (read after the first verdict)

- The points that the author marked as delicate (16:36: multiplicativity of Phi_z only on A_U^**; the induction with the same V; division by z_i; Lemma 5.6 uses only sequences) are the points of my list, nos. 17, 18, 20, 23. No doubt recorded there was left out of the frozen text.
- 16:44: the literature check of the author gives the same two sources of Bourgain for (A) and (B). In addition I found for (C) Davidson-Hartz, Theorem 5.1, and for the bands in (B) Kosiek (1984) and Hedenmalm (1990). `NOTE.md`, Section 1, names Henkin and Gamelin-Kislyakov, Section 4, for (C); the number of the theorem (4.3) and Davidson-Hartz should be added.
- 16:44: the announcement on W^{1,1} is in Section 7.2 of arXiv:2611.29017, not in Section 6.
- 06:50 calls the splittings for A(B_d) and C^(k)(T^d) "standard". This is the right tone also for the public text.
- The heuristic parts of the log (counterexample candidates, sketches for Lip(R^d)) are not used in the frozen text and were not audited.
