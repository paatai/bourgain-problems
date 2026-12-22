# P010: what is known, credit, novelty search (second note)

22 December 2026, begun 13:55 UTC, complete version 15:02 UTC. This note belongs to the paper `papers/p010-translation-invariant-subspaces-isomorphic-l1.tex` and to
`CONSTRUCTOR-2.md`. Theorem numbers are those of the paper. Sources marked * were opened for this work; the others are quoted after a source that is named.

Notation: G compact abelian, Gamma its dual group, Lambda a subset of Gamma, R(Gamma) the coset ring, e_x the character that belongs to x, Q: L^1(G) -> L^1(G)/L^1_Lambda(G) the quotient map.
Lambda is quasi-Cohen if some measure mu has mu^ = 0 outside Lambda and |mu^| >= 1 on Lambda.

## 1. Short answer

1. **Problem 5 was open in print.** The last explicit statement that we found is in Kalton and Pelczynski 1997. We found no later answer.
2. **New, as far as we found:** Theorem 1 (the answer), Theorem 2 (complemented, or a 2-isomorphic copy of c_0 spanned by characters in the quotient), Theorem 3 (three equivalent statements), and the link between the
   criterion of Host and Parreau and the averaged Riesz products (Proposition 8). The proof of the criterion by ranks (Proposition 7) is another proof of a known theorem.
3. **Not new:** all other parts. In particular the structural step (criterion of Host and Parreau, 1978), the implication "GT space => quasi-Cohen" (Kwapien and Pelczynski 1980, Lust-Piquard 1981), and the fact about c_0
   and second duals (Kalton and Pelczynski 1997).
4. **For groups Gamma of exponent 2 the answer follows from published theorems** (Section 5): Cheung, Hatami, Zhao, Zilberstein 2024, with 1980/81 and 1997. We found no place where this is said.
5. **All parts were in print in 1997** (criterion 1978/1986, GT => quasi-Cohen 1980/81, c_0 1997). So it is possible that somebody knew the answer. We found no trace of this. MathSciNet was not accessible.

## 2. The question, and where it was stated as open

- * J. Bourgain, Compositio Math. 43 (1981) 133-144, p. 142, Problem 5: "Let G be an uncountable compact abelian group and E a translation invariant subspace of L^1(G), such that E is isomorphic to L^1(G). Must E be
  complemented?"
- * Publ. Math. Orsay 81-08 (1981), Expose 2 (Dechamps, Queffelec), p. II.6: "Le probleme invariant correspondant a 3.3 est ouvert."
- * Publ. Math. Orsay 89-02 (1989), Expose 4 (Queffelec), p. IV.44: "Rappelons que le cas p = 1 est ouvert dans le theoreme 2 [...]"
- * N. J. Kalton, A. Pelczynski, Math. Ann. 309 (1997) 135-158, arXiv:math/9610211, p. 1: they recall the question and answer Problem 6 (complements of Sidon sets).
- * S. V. Kislyakov's survey (Section 4) does not mention the question.
- Without translation invariance the answer is no (* Bourgain 1981; for L^1 itself * Orsay 81-08, Expose 2, Theoreme 3.3). For 1 < p < 2 the corresponding question has the answer no (* Orsay 89-02, Expose 4, Theoreme 2,
  p. IV.44, from Bourgain's theorem on Lambda(s) sets; for p < 4/3 * Orsay 81-08, Expose 3, Exemple 6).
- L. E. Dor, Ann. of Math. 102 (1975) 463-474, as quoted by Bourgain, p. 133: the range is complemented if ||T|| ||T^{-1}|| < sqrt 2.

## 3. The criterion of Host and Parreau

**What they prove.** Let Gamma-bar be the closure of Gamma in the spectrum of the algebra M(G). Its elements are generalized characters chi with |chi| <= 1.

- * B. Host, F. Parreau, *Sur les mesures quasi-idempotentes et la fermeture de mu\*L^1*, Seminaire sur la geometrie des espaces de Banach (Ecole Polytechnique) 1977-1978, Exposes 21-22 (28 April to 5 May 1978), 19 pp.
  Proposition 5 (p. 9): a criterion for the spectrum of a quasi-idempotent measure to be a Cohen set. Corollaire 1 (p. 12): if E and its complement are quasi-Cohen, then E is a Cohen set.
- * J.-F. Mela, Seminaire Bourbaki 1978/79, Expose 534 (February 1979), pp. 151-169: Theoreme 4 (p. 161), "Lemme du |chi|^2"; Riesz products in Section 7.
- * B. Host, F. Parreau, *Sur un probleme de I. Glicksberg*, Ann. Inst. Fourier 28 (1978), no. 3, 143-164: Lemme 1 (p. 153), Theoreme 1; Section 2 has a short proof of Cohen's theorem. Riesz products over a sequence
  gamma_n -> chi are used here.
- * B. Host, J.-F. Mela, F. Parreau, *Analyse harmonique des mesures*, Asterisque 135-136 (1986): Ch. III, definitions pp. 82-83; Ch. IV, Section 7: Lemme 10 (credited to Host and Parreau), p. 158, with (7.2.9) and (7.2.10);
  Exercice p. 161; Theoreme 10, pp. 161-162; Corollaire, p. 163. Also Ch. III, p. 87 (the estimate (2.2) of the paper, used in the same way) and **Lemme 2, p. 88 (J.-F. Mela)**: if ||chi|| <= 1, |int chi dmu| >= 1 and
  |int chi |chi|^{2k} dmu| <= eps for all k >= 1, then ||mu|| >= C |log eps|. For eps -> 0 this gives the last step in the proof of Proposition 7. The paper cites both places.

**How it gives Theorem 2.** For Lambda quasi-Cohen and not in R(Gamma) the criterion gives chi in Gamma-bar with mu^(chi) = 0 and |mu^(chi |chi|^{2k})| >= 1 for all k >= 1. (The other implication in Lemme 10 always holds for
such a mu, by dominated convergence.) A sequence x_j in Gamma that is chosen close to chi, and Riesz products averaged against exp(-i theta), give the copy of c_0. Complete deductions: `AUDIT-2.md`, Section 6.2, and `BLIND-2B.md`.

**What is not in these texts.** We found no statement about c_0 in L^1/L^1_Lambda and no mention of Problem 5.

**Other places.** * P. Lefevre, D. Li, Colloq. Math. 89 (2001) 169-178, p. 170: Dechamps-Gondim observed that "both quasi-Cohen => Cohen" is a consequence of Host and Parreau 1978. The same paper says (pp. 169-170) that the
name "quasi-Cohen" was introduced by Kwapien and Pelczynski and that complements of Sidon sets are quasi-Cohen (Drury, Glicksberg).

## 4. The implication "GT space => quasi-Cohen" (Theorem 10)

- * S. V. Kislyakov, *Banach spaces and classical harmonic analysis*, Handbook of the Geometry of Banach Spaces, vol. 1 (2001) 871-898, read in the preprint ESI 711 (4 June 1999); copy:
  `targets/bidisc-cotype/refs/esi711_kislyakov.txt`. **Theorem 19 (credited to Kwapien and Pelczynski):** for every compact abelian G, E is quasi-Cohen if and only if every multiplier from L^1_E to L^2_E has its symbol in
  l^2(E). A proof is given. If L^1_E is a GT space, then such a multiplier is 2-summing, so its symbol is in l^2(E) (the l^2 sum of the norms of the images of the characters is controlled). So Theorem 10 follows for all G.
- * F. Piquard (Lust-Piquard), Publ. Math. Orsay 81-08 (1981), Expose 6, Theoreme IV.1 (pp. VI.13-VI.15), G metrizable; it credits the main ideas to Kwapien and Pelczynski.
- * Lefevre and Li 2001, Theorem 2.1, G metrizable.
- S. Kwapien, A. Pelczynski, Math. Nachr. 94 (1980) 303-340: not accessible; quoted after the three sources above.
- The survey has three more relevant places: Theorem 2 (L^1_E is complemented if and only if E is in the coset ring; Rudin, Rosenthal, Cohen); Theorem 15 in Section 14 (Kalton and Pelczynski: if the quotient contains c_0,
  then the kernel is not complemented in its second dual and is not a GT space); Section 17 (quasi-Cohen sets). It says nothing about c_0 in L^1/L^1_E for general quasi-Cohen sets.

*Consequence for the text:* an earlier version of the paper said that we give a proof "for all G". This suggested that the general case was ours. Corrected at 14:46 UTC.

## 5. Groups of exponent 2: a published theorem is almost enough

* T.-M. Cheung, H. Hatami, R. Zhao, I. Zilberstein, *Boolean functions with small approximate spectral norm*, Discrete Analysis 2024, Paper No. 6, 22 pp., arXiv:2409.10634.

**Their setting.** H = F_2^n, ||g||_A = sum of the absolute values of the Fourier coefficients of g, ||1_A||_{A,eps} = inf { ||g||_A : |1_A - g| <= eps }. The set A is *k-affine connected* (Definition 1) if there are no affinely
independent b_0,...,b_k in A such that all sums b_J = sum_{i in J} b_i with |J| >= 3 odd are outside A. **Theorem 2:** for all k, M and eps < 1/2 there is l = l(k, M, eps) such that: if ||1_A||_{A,eps} <= M and if A and its
complement are both k-affine connected, then A is a Boolean combination of at most l cosets.

**Proposition.** Let all elements of Gamma have order at most 2, and let Lambda be quasi-Cohen and not in R(Gamma). Then for every k there are different x_1,...,x_k outside Lambda with
max|a_j| <= || sum a_j Q(e_{x_j}) || <= 2 max|a_j| for all complex a_j. So L^1_Lambda(G) is not a GT space.

*Proof.*
1. Let mu be a measure for Lambda, C = ||mu||^2 and nu = mu * mu~, so that nu^ = |mu^|^2 has values in {0} u [1, C]. Put P(s) = 1 - (1 - s/C)^N with (1 - 1/C)^N <= 1/3. Then P(0) = 0, |P - 1| <= 1/3 on [1, C], and P(nu)
   (powers are convolutions) is a measure of norm at most M' = 2^N with |P(nu)^ - 1_Lambda| <= 1/3. By restriction, || 1_{Lambda n H} ||_{A,1/3} <= M' for every finite subgroup H of Gamma.
2. Fix k. *There is a finite subgroup H such that Lambda n H or H \ Lambda is not k-affine connected.* Otherwise Theorem 2 gives for every finite subgroup H a formula Lambda n H = beta_H(C_1^H,...,C_l^H), with cosets C_i^H in
   H, a Boolean function beta_H of l variables, and l = l(k, M', 1/3) independent of H. Take an ultrafilter U on the set of finite subgroups that contains { H : F in H } for every finite set F. One function beta = beta_H occurs
   for U-almost all H. Let C_i be the set of all x that are in C_i^H for U-almost all H. If x, y, z are in C_i, then x - y + z is in C_i; so C_i is empty or a coset. For every x we get 1_Lambda(x) = beta(1_{C_1}(x),...,1_{C_l}(x)).
   So Lambda is in R(Gamma), a contradiction.
3. So there are affinely independent b_0,...,b_k in D, where D is Lambda or Gamma \ Lambda, such that all b_J with |J| >= 3 odd are outside D. For real t_i in [-1, 1] let R_t = e_{b_0} (1 + t_1 r_1)...(1 + t_k r_k) with
   r_i = e_{b_i - b_0}. The r_i are independent and have the values 1 and -1 with probability 1/2, so ||R_t||_1 = 1. Because of 2 b_0 = 0,
   R_t = e_{b_0} + sum_i t_i e_{b_i} + (combination of the e_{b_J} with |J| >= 3 odd).
4. *Case D = Lambda.* Then mu * R_t = mu^(b_0) e_{b_0} + sum_i t_i mu^(b_i) e_{b_i} has norm at most ||mu||. All coefficients have modulus at least 1. By Khintchine's inequality (the r_i are independent signs) ||mu|| >= c sqrt(k)
   with an absolute constant c > 0. This is impossible for large k.
5. *Case D = Gamma \ Lambda.* The e_{b_J} with |J| >= 3 are in L^1_Lambda, so || Q(e_{b_0}) + sum_i t_i Q(e_{b_i}) || <= 1. Half of the difference for t and -t gives || sum_i t_i Q(e_{b_i}) || <= 1 for real |t_i| <= 1, hence
   <= 2 max|a_i| for complex a_i. The lower estimate holds because f -> f^(b_i) is a functional of norm 1 that vanishes on L^1_Lambda. This holds for all large k, and therefore for all k.
6. So L^1/L^1_Lambda contains l_infinity^n uniformly. By * Kalton and Pelczynski 1997, Corollary 4.4 and Theorem 3.1, L^1_Lambda is not a GT space. QED

With Section 4: for these groups L^1_Lambda is a GT space only if Lambda is in R(Gamma). This is Theorem 1 for the Cantor group and its uncountable versions.

**Comparison.** Our Theorem 2 has all G and an infinite sequence (c_0). Theorem 2 of Cheung et al. has explicit bounds (tower type), and ours has none. They write that an extension to all locally compact abelian groups "seems
conceivable" (p. 4) and list it as an open question (last section). A compactness argument (ultraproducts) and Propositions 7 and 8 of the paper give this extension for all locally compact abelian groups, without explicit bounds: Theorem C in
`BYPRODUCTS-2.md`. This is not audited and not in the paper.

**Related work, opened for this note, without any statement on our question:** * Beke, Goh, Hatami, Jaffe, Naylor, arXiv:2607.14316 (every idempotent Schur multiplier is a finite signed sum of contractive ones); * Carenini,
arXiv:2609.27951; * Goh, Hatami, arXiv:2506.21752; * T. Sanders, arXiv:1804.04050 and arXiv:1610.07092. All of them treat exact idempotents, not approximate ones. J.-F. Mela, Studia Math. 72 (1982) 131-149, as quoted by Cheung et
al.: Cohen's conclusion remains true if ||1_A||_{A,eps} <= c log(1/eps).

## 6. Stable sets, weakly almost periodic sets

The first proof was found by comparing quasi-Cohen sets with stable sets in model theory.

- * T. Sanders, *The coset and stability rings*, Online J. Anal. Comb. 15 (2020), arXiv:1810.10461, Theorem 1.8: sets with ||1_A||_{B} <= M are stable, with a bound. The proof also works for quasi-Cohen sets.
- * G. Conant, *Stability in a group*, Groups Geom. Dyn. 15 (2021) 1297-1330, arXiv:1902.07194: local stable group theory from weakly almost periodic flows. It treats generic types: a stable set is a union of cosets of a subgroup of
  finite index up to a set of measure 0. No statement on types that are not generic, and none on sets outside the coset ring.
- * M. Ziegler, *A note on generic types*, arXiv:math/0608433 (2006), Theorem 1 (folklore of about 1990): in a stable abelian group, if a, b, c are pairwise independent and a + b + c = 0, then a, b, c are generic elements of cosets of
  one connected subgroup, their common stabilizer. **Lemma 6 of the paper is an elementary form of this.**
- W. Ruppert, *On weakly almost periodic sets*, Semigroup Forum 32 (1985) 267-282 (* first pages): A is weakly almost periodic if and only if the closure of A in the weakly almost periodic compactification is open; a characterization by
  double limits; examples. No structure theorem for sets outside the coset ring in the part that we saw.
- C. Chou, Trans. Amer. Math. Soc. (1990) and earlier (sets whose bounded functions are all weakly almost periodic); Bordbar and Pym 1998, 1999 and Ruppert 1990 (idempotents in the weakly almost periodic compactification of Z): abstracts
  only. They show how large this compactification is. Our semigroup T is the image that belongs to one measure.
- The Cantor-Bendixson rank on the closure of an orbit is the local rank of a stable formula. We found no use of it for Problem 5.

A quasi-Cohen set is weakly almost periodic (1_Lambda is a uniform limit of Fourier-Stieltjes transforms). The converse is false: infinite Sidon sets (Drury).

## 7. The origin of the parts of the paper

| Part | Origin |
|---|---|
| Reduction to sets Lambda; complemented <=> Lambda in R(Gamma) | standard (Rudin 1962, Rosenthal, Cohen 1960) |
| Lemmas 4, 5 (semigroup, ranks) | standard ideas; the form with T in L^infinity(abs mu) is close to Host and Parreau |
| Lemma 6 | elementary form of a folklore fact (Ziegler 2006, Theorem 1) |
| Proposition 7 | theorem of Host and Parreau; proof by ranks: this work; last step: follows also from a lemma of Mela (1986, p. 88) |
| Proposition 8, average of Riesz products | Riesz products along a sequence: Host and Parreau 1978; their use for c_0 in the quotient: this work |
| Proposition 9 | special case of Kalton and Pelczynski 1997, Proposition 2.2; direct proof with an argument of Kwapien |
| Theorem 10 | Kwapien and Pelczynski 1980; Lust-Piquard 1981 |
| Theorems 1, 2, 3 | this work, as far as we found |

Four complete proofs exist: the first proof (`CONSTRUCTOR-2.md`); its short form with the constant 2 (`CONSTRUCTOR-3-short-sections-3-4.md`); two blind reconstructions (`BLIND-2.md`, with a hint of one line; `BLIND-2B.md`, without a
hint, with critical idempotents, close to Host and Parreau). The paper is a fifth arrangement; see `CHANGES-PAPER.md`. *Slip in `BLIND-2.md`, Section 11, item 2, without consequence:* for an infinite Sidon set Lambda the space
L^1_Lambda is isomorphic to a Hilbert space and not to l_1; it is reflexive, so the conclusion drawn there is right.

**Known partial results on special sets Lambda** (quoted after the sheet P010, not opened again for this note): P. Lefevre, E. Matheron, O. Ramare, Acta Math. Hungar. 143 (2014) 75-80 (sets with prime frequencies); T. Speckhofer, arXiv:2609.16735
(the spans of the Haar functions of the levels in an infinite set S with infinite complement; preprint). In both cases L^1_Lambda is not isomorphic to L^1. For Speckhofer's sets this also follows from Theorem 1: if 1_Lambda = mu^ for
Lambda = { w_A : max A in S }, then the means m_n of 1_Lambda over the subgroups { A : max A <= n } converge (to a value of mu on a closed subgroup), but m_n is the mean of m_{n-1} and of 1 or 0 according to n in S or not. The paper does not cite these two
works. A sentence could be added.

## 8. Search for an earlier answer (22 December, 13:50 to 15:00 UTC)

| Where | What | Result |
|---|---|---|
| arXiv, full text of the API | "quasi-Cohen"; "quasi-idempotent" with measure; "Host and Parreau" with idempotent; "weakly almost periodic" with "coset"; "weakly almost periodic compactification" with countable; "translation invariant" with "isomorphic to" and "L_1"; "invariant subspace", complemented, "compact abelian group"; "GT-space" with translation; "Grothendieck's theorem" with "translation-invariant"; "complemented subspaces of L_1" with invariant | 0 hits each |
| arXiv | "coset ring" (5), "idempotent theorem" (10), "idempotent Schur multipliers" (6), "approximate spectral norm" (5), "weakly almost periodic" with idempotent (2), "translation invariant subspaces" with "L^1" (1: 1309.4567), "Sidon set" with "c_0" (1: math/9610211) | titles read, seven papers opened; no answer to Problem 5 |
| Crossref | six queries (quasi-Cohen sets; weakly almost periodic sets; idempotents in compactifications; translation invariant subspaces isomorphic to L^1; uncomplemented translation invariant subspaces; quasi-idempotent measures) | nothing new |
| Semantic Scholar | the 47 papers listed as citing Kalton and Pelczynski 1997: all titles read | no title on Problem 5 |
| OpenAlex, zbMATH, Numdam, Internet Archive | searched by the auditor (`AUDIT-2.md`, Section 9.1) | none found |
| zbMATH review of Kislyakov's survey | read through the MaRDI portal (item Q2760186) | same topics as the preprint |
| Web search | about ten queries on Problem 5, "quasi-Cohen" with c_0, GT, second dual | only the papers named above |

**Two false statements in automatic summaries of search engines.**
1. "Kalton and Pelczynski answered Problem 5 negatively in 1997." Wrong: they answered Problem 6 (complements of Sidon sets) and recall Problem 5 in the introduction.
2. "Kwapien and Pelczynski proved in 1980 that L^1_Lambda is a GT space only if Lambda is in the coset ring." This cannot be right: Bourgain 1981, the two Orsay texts and Kalton and Pelczynski 1997 (with Pelczynski as an author) state the
   question later as open, and the theorem that Kislyakov quotes from this paper gives only "quasi-Cohen".

## 9. What could not be checked

1. MathSciNet reviews (no access), Google Scholar and Google Books (no usable answers).
2. S. Kwapien, A. Pelczynski, Math. Nachr. 94 (1980) 303-340; L. E. Dor 1975; W. Rudin, Proc. Amer. Math. Soc. 13 (1962) 429-432: cited after other sources, and the paper says so.
3. The printed chapter of Kislyakov (the preprint was read).
4. Theses and unpublished seminar notes, for example from Orsay, Warsaw and Saint Petersburg between 1980 and 2000. The answer is a short step from the texts of Host and Parreau for a reader who knows Kalton and Pelczynski 1997. A question to
   an expert (for example D. Li or P. Lefevre) would be the best check. This is a decision for the curator.

## 10. Corrections of earlier statements in this folder

1. Sheet P010, "Previous results": "the extension to general G is routine" is replaced by the reference to Kislyakov, Theorem 19 (`SHEET-TEXT-2.md`, part (c)).
2. First version of this note, item 1: "the closest result is Cheung et al." The criterion of Host and Parreau is closer, because it covers all G.
3. "No access to Kislyakov's survey" (paper, version of 14:35): wrong, the preprint was on the disk.
4. The sentence "the proof gives no bound for the norm of a projection in terms of ||mu||" (paper, versions up to 14:46) was too weak: such a bound does not exist (Remark 14(3) of the paper, from the audit).
5. `CONSTRUCTOR-2.md`, Remark 1 ("What is new") claims too much for the structural step; the corrected wording is in `AUDIT-2.md`, Section 11. The file itself stays frozen; the paper is right on this point.
