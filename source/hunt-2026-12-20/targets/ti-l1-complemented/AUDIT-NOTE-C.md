# AUDIT of the note "Sets with small approximate spectral norm in locally compact abelian groups"

Hostile auditor, 22 December 2026. AI-generated. No human has checked this report.

Audited file: `papers/p010-approximate-idempotents-abelian-groups.tex`, sha256 `d9f22bd9f2d2c595d29b933552083b397bd5b525dc36291c7d7ddf0b94470ad5` (frozen copy: `audit-note-C/note.frozen-d9f22bd9.tex`).
PDF: sha256 `defb0cfb78cd6cbfc3996a551d8c97cb39e7e1560974dc79dc1c6d4f821cf4c6`, 6 pages. I compiled a copy of the source: same text, no overfull boxes, no undefined references. I looked at all pages as images.
List of changes: `CHANGES-NOTE-C.md`, sha256 `a8413a00ab6e46779057404556efd737db0df4d046c390146e4036f275027279` (frozen copy in `audit-note-C/`).

Sources: CHZZ = Cheung, Hatami, Zhao, Zilberstein, Discrete Anal. 2024:6 (arXiv:2409.10634, layout of the journal). GS08 = Green, Sanders, Ann. of Math. 168 (2008) (arXiv:math/0611286). Sa20 = Sanders, J. Fourier Anal. Appl. 26 (2020) (arXiv:1610.07092).
Me80, Me82 = Méla, Séminaire Bourbaki 534, and Studia Math. 72 (1982). HMP86 = Host, Méla, Parreau, Astérisque 135-136. HP78a = Host, Parreau, seminar 1977-78, exposés 21-22. HP78b = Host, Parreau, Ann. Inst. Fourier 28 (1978), no. 3, 143-164. All of them are on this disk, and I read the cited places in them.

STATE: final. Two passes over all proofs.

## 0. Verdict

**VALID WITH MINOR FIXES.** Theorem 1 (i) and (ii), Proposition 2, Lemmas 3, 4, 5, formulas (2.1) and (4.1), facts (1) and (2) of Section 3 and Remarks (1) to (4) are correct as printed. I found no gap. Two fixes are required. Both concern credit and the claim of novelty, not the mathematics.

The three most important points:

1. **R2 (required). The claim of novelty is too wide.** The sentence says that "the condition on finitely many elements x_1,...,x_k" is new outside F_2^n. For part (ii) this is not right. For finite abelian groups, "small norm implies connected" is proved in GS08 (proof of Proposition 7.1) with the same tools (Riesz product, fourth moment), and in another form in Sa20, Proposition 9.2. The argument of GS08 gives (ii) for finite H, up to the constant. New, as far as we know, is only part (i). The wide wording comes from my own earlier report (F1 in `AUDIT-BYPRODUCTS.md`); it was my mistake.
2. **R1 (required). A source is missing.** The proof of the criterion in HMP86 follows, in its own words, the paper HP78b. The note does not cite it.
3. **R3 (recommended). The question of CHZZ is quoted without their next sentence** ("we believe this is possible") and without their remark on p. 4 that a "proper generalization of the notion of affine connectivity" is needed.

There is also a free improvement: the count in Section 4 becomes shorter and gives sqrt(k/48) in place of sqrt(k/80) (O1).

**[GATE], the wording that I accept:** "The same agent then audited the present text line by line and found no gap." Conditions in Section 9.

## 1. Claim as stated

Let H be a locally compact abelian group, A a subset of H, g in B(H), ||g|| <= M, |1_A - g| <= eps < 1/2 on H. A set D is *k-connected* (k >= 3) if for all x_1,...,x_k in D there is eta in {-1,0,1}^k with sum 1, at least three nonzero entries, and x_eta in D.

- **Theorem 1(i).** If A and H \ A are k-connected, then A is a Boolean combination of at most l(k, M, eps) open cosets. The number l does not depend on H and A. No explicit bound.
- **Theorem 1(ii).** If A or H \ A is not k-connected, then ||1_A||_{B(H)} >= sqrt(k/80).

## 2. Does it answer the question?

Yes, for abelian groups. The question is on p. 19 of CHZZ, first item (the quotation in the note is verbatim). Theorem 2 of CHZZ asserts only that l(k, M, eps) exists, so an answer without an explicit bound is an answer to the question as printed. The note says that it has no explicit bound and that CHZZ have a tower bound for F_2^n.

CHZZ leave open which notion replaces affine connectivity. The notion of the note is suitable: for F_2^n it is their Definition 1 with k-1 in place of k, and Theorem 1 gives the same equivalence as theirs. For sets with (1.1) the norm ||1_A||_{B(H)} is bounded if and only if A and H \ A are k-connected for a bounded k.

Nonabelian groups are not treated. The note says so in the abstract, in Section 1 and in Remark (4).

The note does not claim to answer a question of Bourgain. This is right, and it says so.

## 3. Step-by-step check (two passes)

| No. | Place | Result |
|---|---|---|
| 1 | Section 1: B(H), spectral norm, Cohen's theorem, "Boolean combination of cosets" | OK. The last notion is the "coset complexity" of CHZZ, pp. 2 and 4. |
| 2 | Example {±3^j}, M = 2/eps | OK. g = (R - 1)/eps with R = prod(1 + 2 eps cos 3^j t). Value 1 on the set, between 0 and eps outside, norm at most 2/eps. Me82, 1.7 has the same example. |
| 3 | Definition; translation invariance; cosets are k-connected | OK. Repetitions among the x_j are allowed, and this changes nothing: by (4.1) the entries of a violating tuple are different. |
| 4 | "the same as (k-1)-affine connected" for F_2^n | OK. x_0 = a_0, x_i = a_0 + a_i. A sum with \|T\| >= 2 is a sum of an odd number >= 3 of the x_j, and every odd set carries signs with sum 1. |
| 5 | \|\|1_A\|\| <= 3^l; "k > 80 \|\|1_A\|\|^2"; eps = 0 contains the uniform form of Cohen's theorem | OK. |
| 6 | Section 2: T is compact, closed under products and conjugation; phi and v are continuous | OK. phi(T) lies in the union of two disjoint closed discs, because this holds on a dense set. |
| 7 | pi, S, addition on S, separate continuity | OK. pi(h) determines pi(hf): the two limits are correct, for the conjugate with -y_i. pi is a quotient map, because T is compact and S is Hausdorff. |
| 8 | E -> [E] is an isomorphism of the algebra A onto the clopen sets of S | OK. V -> {x : x. in V} is a Boolean homomorphism, injective by density, onto by compactness, with inverse E -> [E]. |
| 9 | Lemma 3(a), (b) | OK. (b): minimal closed L with pi(L) = K; the lower semicontinuous function N has a point of continuity on L (Baire, T need not be metrizable); then weak* convergence at this point is convergence in L^2. |
| 10 | Lemma 4 | OK. p - p = q - q for p = x + q. In the converse, m(p-p) lies in all the sets [-x + C], and these are equal or disjoint. |
| 11 | Remark before Lemma 5 on (7.2.9), (7.2.10) of HMP86 | OK. D = A means that (7.2.9) fails, D = Gamma \ A means that (7.2.10) fails. |
| 12 | Lemma 5: ideals; Y' is an ideal; minimal ideal that is not good | OK. Y' differs from Y by Lemma 3(b). Chains: compactness. S is not good, the empty set is good. |
| 13 | Lemma 5: [A △ C] ∩ Y is finite and not empty | OK. It is compact, and all its points are isolated in Y. |
| 14 | Lemma 5: claim p + p in Y' | OK. If not: y_i + p = p + p, so p + e = p and e + e = e; e is in Y and isolated in Y; V = {q : q + e = e} is clopen; V ∩ Y = {e}; [K] ∩ Y = {p}. Since p is not in Y', the set C △ K is still admissible, and the number of points goes down by one. This is also a contradiction if no point remains, because then Y would be good. |
| 15 | Lemma 5: last paragraph | OK. For m >= 1, p + m(p-p) = (p+p) + (-p + (m-1)(p-p)) is in Y'. Then Lemma 4. |
| 16 | Proposition 2, formula (2.1) | OK. n = 0: m >= 1, because at least three entries are nonzero and the sum is 1. Step n -> n+1: one variable is changed, so separate continuity is enough, and there are finitely many eta. The set [D] is open and contains p, so x_{n+1} can be taken in D. |
| 17 | Section 3, facts (1) and (2) | OK. (1) needs a choice of x_n in E_n △ F_n. (2): "for almost all n not a coset" splits into two cases, one of which holds for almost all n. |
| 18 | Section 3: A_n is clopen; mu_n; weak* limit; \|mu^ - 1_A\| <= eps | OK. The projection Gamma -> H_n is continuous because Gamma is discrete. The norm of an image measure does not increase. |
| 19 | Section 3: A and Gamma \ A are k-connected | OK. Finitely many eta, so one of them occurs for almost all n. |
| 20 | Section 3: K_i = lim K_{i,n}; openness; contradiction | OK. Here it is needed that the K_i belong to the algebra A, and this is what Proposition 2 gives. "n >= r" is possible because the ultrafilter is free. |
| 21 | (4.1) | OK. The last step uses a third index, so k >= 3. |
| 22 | Section 4: nu, R_theta, P, norm of P at most 2, nu * P = f | OK. The coefficient of e_{x_j} in P is 1: x_eta = x_j with \|eta\| >= 3 is impossible, because x_j is in D. |
| 23 | Section 4: fourth moment <= 5k^2, Hölder, sqrt(k/20), sqrt(k/80) | OK. The count is not sharp; see O1. |
| 24 | Case D = H \ A | OK. A is not empty, because H is k-connected. |
| 25 | Remark (1), gap condition | OK. In Section 3 one takes A_n = {\|g_n\| >= 1}, which is clopen for the same reason. |
| 26 | Remark (2), {1, 2, 3, ...} | OK. Largest minus smallest plus the third one. |
| 27 | Remarks (3), (4) | OK. |

**An example worked out by hand** (and checked by T6). Gamma = Z, A = 2Z ∪ {3^j : j >= 1}. Let p be the limit of the points 3^j, let e be the limit of the even numbers whose distance from the set {±3^j} tends to infinity, and let o = 1 + e. Then S consists of the points x., x + p, x - p (x in Z), e and o. We have p + p = p - p = e = e + e and p + e = o.
The set Y = (p + Z) ∪ {e, o} is the minimal ideal that is not good, Y' = {e, o}, one can take C = 2Z, and [A △ C] ∩ Y = {p}. Here p is in [A] and p + m(p-p) = o is not in [A]. So D = A, as Lemma 5 says, and the choice (2.1) gives x_j = 3^j.

**Does it prove too much?** No. The non-decomposable eps-idempotent measures of Méla (Me82, Théorème 1(b), norm at most 2|log eps| + 6) exist for every eps. Here A is a dissociated sequence (Me82, Section 7.1). It is not a finite Boolean combination of cosets, but it is not k-connected for any k. Progressions {1,...,s} in Z are 3-connected with 3-connected complement; their approximate norm tends to infinity with s for every eps < 1/2 (test with sum over 0 < |n| <= N of g(n)/n). So the norm M cannot stay bounded, and (i) is not violated. Both examples agree with the theorem.

## 4. The places listed in CHANGES-NOTE-C.md

1. *Definition without (a')*: correct. (4.1) is automatic for a violating tuple (T1: all subsets of 11 small groups).
2. *Lemma 5 without ranks*: correct, items 12 to 15. The minimal ideal replaces the point of maximal rank; the number of points of [A △ C] in Y replaces the number of points of maximal rank.
3. *Direct choice (2.1)*: correct, item 16. It is shorter than the old proof, and only separate continuity is used.
4. *v with two discs*: correct, item 6. Remark (1) is correct, too.
5. *Full product and ultrafilter*: correct, items 17 to 20. There is no hidden use of Los's theorem.
6. *Section 4*: correct, items 21 to 24.
7. *Remark (2)*: correct, item 26.
8. *Statements about the literature*: Me82, Théorème 1 (a), (b) and 1.7: correct, with the printed constants. Sa20, Theorem 10.1 (with delta = 1; finite abelian groups; bound exp(O(M^4 log^8 2M))): correct. GS08, Section 9 (error e^{-CM^4}): correct. CHZZ, Remark 4: correct.

## 5. Computations

Own programs in `audit-note-C/`, one core, all assertions passed.

| Program | What it checks |
|---|---|
| `t1_definition.py` | All subsets D of Z_5,...,Z_11, Z_2^3, Z_2xZ_4, Z_3^2, Z_2xZ_6, k = 3 (for the small ones also k = 4). Every violating tuple satisfies (4.1) and has different entries. The definition with (4.1) as an extra condition is the same. Invariance under translation and reflection. k-connected implies (k+1)-connected. All cosets are 3-connected. In F_2^3 all 256 sets: k-connected if and only if (k-1)-affine connected, with Definition 1 of CHZZ written literally. |
| `t2_lower.py` | Section 4 with exact fractions, 9 groups with and without torsion, 43 cases (group, k) with 150 violating tuples each: norm of P at most 2, nu * P = f also for the largest possible D, fourth moment, Hölder. |
| `t3_examples.py` | {±3^j}: coefficients of (R-1)/eps for four values of eps, exact. Not k-connected for k = 3,...,8. {1,2,...}. Bound 3^l for l <= 3. |
| `t4_cyclic.py` | A look at Theorem 1(i) from outside. In Z_p, p prime, the only cosets are points and Z_p. All sets for p = 7, 11, 13, 17, 19 (up to x -> ax+b and complements), approximate norm by linear programming, eps = 0.25 and 0.4. For k = 3, p <= 19, A and its complement are both 3-connected only if A is an arithmetic progression. The smallest norm for \|A\| = s grows with s and hardly depends on p (eps = 0.25: 0.75, 0.83, 0.90, 0.95, 0.99, 1.02, 1.05, 1.09, 1.14 for s = 1,...,9, p = 19). This agrees with the theorem. It is not a proof of anything. |
| `t5_green_sanders.py` | Relation to GS08, Definition 6.4 (see R2), and the sharper count (see O1), all subsets of 9 small groups. |
| `t6_example.py` | The example in Section 3. |

The two programs of the author, `checks-note-C/check_def.py` and `check_lower.py`, give the same output again.

## 6. Literature check

**Citations.** I compared every citation with the source, except [Co60] (not read; the theorem is quoted in CHZZ, GS08, Sa20 and HMP86). All are correct, with the right numbers and pages. The bibliographic data are right.

**Host and Parreau.** The credit for the criterion is right, and it is given at all important places (abstract, Section 1, before Lemma 5). One source is missing: HMP86, p. 157, calls Lemme 10 "une variante du lemme-clé de [10]", and the proof on p. 158 begins with "Nous reprenons pour l'essentiel la démonstration de B. HOST et F. PARREAU dans [10]". Here [10] is HP78b (p. 173). See R1.

**Cheung et al.** All statements about their paper are right (Definition 1, Theorem 2, Remarks 2 and 4, Lemma 1, Lemma 3, both questions). See R3 for what is left out.

**Cohen, Green and Sanders, Sanders.** The statement about GS08, Theorem 1.2, is right. A better bound is in Sa20, Theorem 12.2 (O2). The relation of (ii) to GS08 and Sa20 is not described; this is R2.

*Details for R2.* GS08, proof of Proposition 7.1: let G be a finite abelian group, let f have norm at most M in A(G), and let f be close to integers. Then the support D of the integer part of f^2 is m-arithmetically connected with m = 50M^4 (rounded up), after a translation such that 0 is not in D. The proof takes dissociated elements a_1,...,a_m of D with no further element of D in their span, multiplies with a Riesz product, and compares the second and the fourth moment. This is also the proof in Section 4 of the note. The difference is the condition sum(eta) = 1, which comes from the average over theta (Me82, Section 7.1, uses the group G x T for this).
The two notions are related as follows. *If D in H is not k-connected, then D x {1} in H x (Z/NZ), N >= k+2, is not k-arithmetically connected in the sense of GS08, Definition 6.4.* Proof: let x_1,...,x_k be a violating tuple. If a combination of the (x_j, 1) with coefficients eta_j in {-1,0,1} is 0, then sum(eta) = 0 and x_eta = 0, because |sum(eta)| <= k < N. So eta = 0 by (4.1), and the (x_j, 1) are dissociated. If the combination is in D x {1}, then sum(eta) = 1, because 1 - N < -k, and x_eta is in D. So |eta| = 1, and it is one of the (x_j, 1). The same holds in H x Z. The converse is false (D = {0, 1, 2} in Z, k = 3). T5 confirms both statements.
The set D x {1} does not contain 0, and its indicator function has the same norm as 1_D. So for finite H the argument of GS08, applied to D x {1}, gives (ii) with another constant. (For an indicator function the square f^2 is not needed. The parameter 50M^4 as printed would give only the exponent 1/4 in place of 1/2.)
Sa20, Proposition 9.2: if the error is at most exp(-CM), then the set is (O(M^3), O(M))-arithmetically connected. In Sa20 the coefficients are integers with bounded sum of absolute values, and at least two of them are 1 or -1. So this statement is similar to (ii), but it does not contain it.

**Is (i) new?** I found nothing that contains it. My search for the earlier report (20 arXiv queries, the papers that cite CHZZ in Semantic Scholar and OpenAlex) is described there. New today: 24 more arXiv queries (`audit-note-C/refs/arxiv_search_noteC.txt`), two web searches, and zbMATH Open (CHZZ is Zbl 1571.42003; five citing entries, all known to me). No extension of Theorem 2 of CHZZ to other groups.
The nearest result that I found today is A. Martin-Pizarro, D. Palacín, J. Wolf, *A model-theoretic note on the Freiman-Ruzsa theorem*, Selecta Math. 27 (2021), no. 4, Paper No. 53 (arXiv:1912.02883), Proposition 4.3. There a set in an arbitrary abelian group with a "weakly normal representation" of bounded complexity is a Boolean combination of a bounded number of cosets, and the subgroups are Boolean combinations of translates of the set. The proof is a compactness argument with an ultraproduct. The hypothesis is different (nothing about Fourier transforms), so (i) does not follow. But it is a precedent for the method of Section 3 (O3).

## 7. Required fixes

**R1 (credit).** Section 1, "What was known". After "and our form is close to the last one." add:

    The proof in \cite{HMP86} follows the paper \cite{HP78b}, in which Host and Parreau solved a problem of Glicksberg.

New entry in the bibliography (it is the entry of the P010 paper; the present [HP78] can keep its name or become [HP78a]):

    \bibitem[HP78b]{HP78b} B.~Host and F.~Parreau, \emph{Sur un probl\`eme de I.~Glicksberg: les id\'eaux ferm\'es de type fini de $M(G)$}, Ann. Inst. Fourier (Grenoble) \textbf{28} (1978), no.~3, 143--164.

**R2 (credit and novelty).** Same paragraph. Old:

    In the proof of (ii) we use an average of Riesz products as M\'ela in \cite[Section~7.1]{Me82}; for $\F_2^n$ see \cite[Lemma~3]{CHZZ24}. Except for $\F_2^n$, we did not find in the literature the uniformity in the group in (i) and the condition on finitely many elements $x_1,\dots,x_k$. As far as we know, these parts are new.

New:

    Part (ii) is close to known results. Green and Sanders proved, also with a Riesz product and the fourth moment, that a set $D\not\ni0$ in a finite abelian group is arithmetically connected, with a parameter that depends only on the norm of $1_D$ \cite[proof of Proposition~7.1]{GS08}; see also \cite[Proposition~9.2]{Sa20}. If $D\subset H$ is not $k$-connected and $N\ge k+2$, then $D\times\{1\}\subset H\times(\Z/N\Z)$ is not $k$-arithmetically connected in the sense of \cite[Definition~6.4]{GS08}. So for finite $H$ their argument gives (ii) with another constant. The average of Riesz products in our proof is as in \cite[Section~7.1]{Me82}; for $\F_2^n$ see \cite[Lemma~3]{CHZZ24}. Except for $\F_2^n$, we did not find (i) in the literature, that is, a bound that does not depend on the group, for every $\eps<\frac12$ and under a condition on finitely many elements $x_1,\dots,x_k$. As far as we know, this is new.

## 8. Recommended and optional changes

**R3 (recommended).** Section 1, after the quotation of the question:

    The authors believe that this is possible, with ``a proper generalization of the notion of affine connectivity'' \cite[pp.~4 and~19]{CHZZ24}.

**O1 (shorter proof, better constant).** In a violating tuple 2x_i = x_l + x_m with different i, l, m is impossible, because then x_l + x_m - x_i = x_i is in D. So two of the three classes of non-trivial solutions are empty. Replace the text from "For all other solutions" to "$\ge\sqrt{k/20}$" by:

    For all other solutions $\{i,j\}$ and $\{l,m\}$ are disjoint, because the $x_j$ are different. The case $i\ne j$, $l\ne m$ is excluded by \eqref{eq:indep}. If $i=j$ and $l\ne m$, then $x_l+x_m-x_i=x_i\in D$, which contradicts the choice of $x_1,\dots,x_k$. In the same way $i\ne j$, $l=m$ is excluded. So $i=j$ and $l=m$, and there are at most $k(k-1)$ such solutions. Hence $\norm f_4^4\le3k^2$. By H\"older's inequality $\norm f_1\ge\norm f_2^3\,\norm f_4^{-2}\ge\sqrt{k/3}$, and hence $\norm{1_D}_{B(H)}\ge\sqrt{k/12}$.

Then sqrt(k/80) becomes sqrt(k/48) in Theorem 1(ii), and "k > 80 ||1_A||^2" becomes "k > 48 ||1_A||^2" in Section 1. No other place changes. Checked by hand, by T2 and by T5. The count 3k^2 - 2k is attained in F_2^n.

I inserted R1, R2, R3, O1 and the accepted [GATE] sentence into a copy of the note, exactly as printed here, and compiled it: 7 pages, no overfull boxes, no undefined references. Page 7 contains only a part of the bibliography.

Small things, all optional:

- **O2.** Section 1, after "that does not depend on $H$": "; a better bound is in \cite[Theorem~12.2]{Sa20}".
- **O3.** Section 1, "a standard compactness argument with an ultrafilter": add "(for a similar argument see [MPW21, Proposition 4.3])", with the data in Section 6 above.
- **O4.** "For nonabelian groups the question remains open": "As far as we know, the question remains open for nonabelian groups." The same in the abstract.
- **O5.** Abstract: "at least $c\sqrt k$ with an absolute constant $c>0$".
- **O6.** After (1.1): "A measure with this property (for some set $A$) is called $\eps$-idempotent in \cite[D\'efinition~1]{Me82}."
- **O7.** Search record: "Semantic Scholar, OpenAlex and zbMATH Open".
- **O8.** [Me80]: add "Lecture Notes in Math. 770".
- **O9.** Section 3 uses $\ulim$ for sets and for numbers. One sentence is enough: "For bounded sequences of numbers $\ulim$ is the usual limit along $\cU$."
- **O10.** Remark (2): Sa20, Section 9, example (iii), uses the same kind of set (N in Z) for arithmetic connectedness.
- **O11.** After the definition, "There $\sigma(\eta)$ is arbitrary": this is right, but it is not the only difference. More exact: "There $\sigma(\eta)$ is arbitrary and the other conditions on the coefficients are slightly different".

## 9. [GATE] and wording

**[GATE], accepted, exactly:**

> The same agent then audited the present text line by line and found no gap.

It replaces "[GATE: The same agent has compared the present text with its report.]". The sentences before and after it are true and stay. In particular "There was no independent reconstruction of the proofs" must stay.
The sentence is true for the file with sha256 `d9f22bd9...`. It remains true if R1, R2, R3 and any of O1 to O11 are inserted as printed here. For every other change I have to see the difference first.

**Accepted for a list or a web page:** "Theorem 2 of Cheung, Hatami, Zhao and Zilberstein (Discrete Anal. 2024:6) extends from F_2^n to all locally compact abelian groups, without an explicit bound. This answers the abelian part of the first question in their last section. The main step is a criterion of Host and Parreau. AI-generated, unrefereed, not checked by a human."

**Rejected:** "answers the question" without "for abelian groups"; "quantitative"; every sentence that calls part (ii) or the criterion new; "answers a question of Bourgain".

## 10. What I could not check

- Not read: Cohen 1960; De Leeuw and Katznelson, Israel J. Math. 8 (1970), 213-229; Ramsey and Wells, Michigan Math. J. 24 (1977), 13-19; Host and Parreau, C. R. Acad. Sci. Paris 287 (1978); Pigno and Smith, *Almost idempotent measures on compact abelian groups*, J. Funct. Anal. 38 (1980), 61-70, and *Semi-idempotent and semi-strongly continuous measures*, J. Funct. Anal. 44 (1981), 138-162 (the publisher's site refused access). HMP86, p. 81, describes the first of these results as a theorem for the circle and for measures of small norm, and the work after it as inspired by the method of Cohen and Davenport. A uniform statement like (i) in one of them is unlikely, but I cannot exclude it.
- No access to MathSciNet; Google Scholar was not used.
- The published versions of GS08 and Sa20 were not compared with the arXiv versions. The note says "cited version" for both.

## 11. Independence

I audited the earlier version of this result (`AUDIT-BYPRODUCTS.md`), and I proposed the translation invariant definition, the estimate in Section 4 and now the shorter count O1. So I am not an independent checker for part (ii); its proof is short, and another reader should look at it. The proofs of Lemma 5, (2.1) and Section 3 were written by the author, and I saw them for the first time in this text.

## 12. Verdict

**VALID WITH MINOR FIXES**: R1 and R2 are required, R3 is recommended, O1 to O11 are optional.

## 13. Check of the final version (22 December 2026, 18:22 UTC), by a different agent

**Who wrote this section.** The agent that wrote `AUDIT-3.md` (second audit of the P010 paper). I am not the author of Sections 0 to 12, and I had no part in the note. I read the note and this report for the first time today, after 18:13 UTC. Sections 0 to 12 are unchanged (sha256 of this file before the addition: `a5d471c8f1d31b2559dd82d559623f6157592712359c2f553d839c956d11f90e`).

**Answer.** The mathematics and the statements on the literature in the changed places are right (only the claim of novelty was not checked), and Section 4 of the note is right as a whole. But I cannot confirm the accepted sentence. Its condition in Section 9 ("For every other change I have to see the difference first") is about the author of Sections 0 to 12. Point 6 gives two ways to settle this, with the exact text.

**1. Sums and comparison.**

| File | sha256 |
|---|---|
| final tex | `5aa6b1202e3d320fe5c1955bbb7ad0aca81669c9a36865392b7dccf502537552` |
| final pdf | `81fb5f133b6ea9be80f41422f974017bfd1bb3a593692fc0b454c754ab8191e3` |
| copy `audit-note-C/note.with-R1-R2-R3-O1.tex` | `9bdec8f6f4bb9fc978a1a2bcbb3d6e79f9c7a91f3dde0f9d1d605b38aad43642` |

- The final tex is the copy with the four listed differences, byte for byte (compared by program).
- The copy is the frozen version `d9f22bd9...` with R1, R2, R3, O1 and the accepted sentence. There is no other change.
- I compiled the final tex: 7 pages, no warnings, same text as the PDF in `papers/`. No "k/80", "5k^2", "[HP78]" or "[GATE" is left.

**2. Difference (1) is right.** I compared it with GS08 (arXiv version), Definition 6.4 and the proof of Proposition 7.1. Let x_1, ..., x_k be a violating tuple in D, let N >= k+2 and a_j = (x_j, 1), and let f be the indicator function of D x {1}.

- *The a_j are dissociated.* If the combination of the a_j with coefficients eta is 0, then sigma(eta) = 0, because |sigma(eta)| <= k < N. So x_eta = 0, and eta = 0 by (4.1).
- *No other element of D x {1} is in their span.* If the combination is in D x {1}, then sigma(eta) = 1, because 1 - N < -k and 1 + N > k. So x_eta is in D, and |eta| = 1.
- *Upper bound.* Their Riesz product p has p(a_j) = 1/2, so f p is half the sum of the indicator functions of the points a_j. Since f^2 = f, their estimate is ||f p|| <= ||f|| = ||1_D||.
- *Lower bound.* They allow only three cases for a_i + a_j = a_l + a_m. For these a_j this is right (point 3). So their Hölder step gives ||1_D|| >= sqrt(k/12). This is the constant of the note, and "with another constant" is not right any more. The passage from D to its complement is as in Section 4.

The remark on GS08 in `CHANGES-NOTE-C.md` is also right. For dissociated elements alone the three cases are not all cases: {1, 5, 9} is dissociated in Z/NZ for N >= 16, and 5 + 5 = 1 + 9. For every i there is at most one pair {l, m} with 2a_i = a_l + a_m, so n dissociated elements have at most 4n further solutions. With the weights in their proof, the factor 3 becomes at most 5, and 81M^4 in place of 50M^4 (rounded up) is enough. The statement in the note, that the parameter depends only on the norm, is not affected.

**3. The count 3k^2 - 2k is right.** The x_j are different by (4.1).

- Trivial solutions, (i,j) = (l,m) or (i,j) = (m,l): k^2 + k^2 - k = 2k^2 - k.
- For every other solution {i,j} and {l,m} are disjoint. If i, j are different and l, m are different, then (4.1) excludes it. If exactly one of i = j, l = m holds, say i = j, then x_l + x_m - x_i = x_i is in D with three nonzero coefficients, which a violating tuple excludes. So i = j and l = m, and there are at most k^2 - k such solutions.
- Together at most 3k^2 - 2k <= 3k^2. Equality holds if and only if all 2x_j are equal, for example in F_2^n.

This gives ||f||_1 >= sqrt(k/3) for f = e_(x_1) + ... + e_(x_k), then ||1_D|| >= sqrt(k/12) and ||1_A|| >= sqrt(k/48).

**4. Section 4.** I derived every line again: (4.1), the remark on F_2^n (compared with CHZZ, Definition 1), the measure nu, R_theta and P, the bound 2 for the norm of P, nu * P = f, the count, Hölder's inequality and the case D = H \ A. No error. So part (ii) now has the second reader that Section 11 asks for.

**5. The other changes.**

- Difference (2), the abstract: agrees with Theorem 1(ii).
- Difference (3), the new sentence in the Provenance: agrees with the record in `CHANGES-NOTE-C.md`. The program of the writer, `check_section4_final.py`, gives the same output again.
- Difference (4), the label: allowed by R1, and changed everywhere (lines 81, 122 and 212).
- R1, R2, R3: I compared the statements with HMP86 (pp. 157-158 and its item [10]), GS08, Sa20 (Proposition 9.2), Me82 (Section 7.1) and CHZZ (pp. 4 and 19). They are right. The words "As far as we know, this is new" in R2 were not checked.

**6. The accepted sentence.** "The same agent then audited the present text line by line and found no gap" speaks about the author of Sections 0 to 12. As far as I know, that agent has not seen differences (1) to (3), because the request to look at them came to me. My check cannot take the place of its check. There are two ways:

(A) The author of Sections 0 to 12 looks at differences (1) to (3) and confirms the sentence. Then the final file can stay as it is.

(B) Two sentences next to each other are replaced. The new text is true now and needs no further confirmation.

OLD: `The same agent then audited the present text line by line and found no gap. Because the estimate in Section~\ref{sec:lower} is due to this agent, the agent that wrote the note also checked that section line by line, and it found no error.`

NEW: `The same agent then audited the text line by line and found no gap. Because the estimate in Section~\ref{sec:lower} is due to this agent, the agent that wrote the note also checked that section line by line, and it found no error. After the second audit the count in Section~\ref{sec:lower} and some sentences were changed, mostly as the auditor had proposed. A third agent, which had no part in the note, checked these changes and Section~\ref{sec:lower}, and it found no error.`

I recommend (B), because it also tells the reader that a third agent checked Section 4. I tested it on a copy: 7 pages, no warnings. The final tex with exactly this replacement is `audit3/note-5aa6b120-with-replacement-B.tex`, sha256 `9244385264a75eefc55ea1ae4393d0d9394c5baa9ccfa083eaf9764fd11949d2`. For this file I accept the sentence about the third agent; it needs no further comparison.

**7. Program.** `audit3/checks/c3_note_count.py` (output next to it, one core, 10 seconds, all assertions passed). It takes all violating tuples for k = 3, 4, 5 in small groups, up to translation and order (32 pairs of a group and a number k), and random ones for k = 5, 6, 7 in 8 larger groups. It checks (4.1), the count and the form of all solutions, and the two statements on D x {1} in point 2. For a part of the tuples it also checks the Riesz product and that the norm of f p is between sqrt(k/12) and ||1_D||. It confirms the example {1, 5, 9} and the bound 4n.

**8. Not checked.** Sections 2, 3 and 5 of the note: I read them once and noticed no error, but I did not derive them; for them the check in Section 3 of this report stands. The claim that part (i) is new: I made no search. The published versions of GS08 and Sa20.

## 14. Comparison of the final version (22 December 2026, 18:25 UTC), by the author of Sections 0 to 12

**VALID.** There are exactly the four listed differences, all four are correct, and the PDF belongs to the tex.

- tex: `papers/p010-approximate-idempotents-abelian-groups.tex`, sha256 `5aa6b1202e3d320fe5c1955bbb7ad0aca81669c9a36865392b7dccf502537552`
- pdf: `papers/p010-approximate-idempotents-abelian-groups.pdf`, sha256 `81fb5f133b6ea9be80f41422f974017bfd1bb3a593692fc0b454c754ab8191e3`, 7 pages

**The accepted sentence.** I have now seen all four differences. The sentence "The same agent then audited the present text line by line and found no gap." is true for this version. This is way (A) in Section 13, point 6, so the file can stay as it is. Another agent wrote Section 13 while I made this comparison. I made my checks before I read it, and we agree on the mathematics.

**The files (compared by program).** From the audited file (`d9f22bd9...`) to my copy `audit-note-C/note.with-R1-R2-R3-O1.tex` (`9bdec8f6...`) only R1, R2, R3, O1 and the accepted sentence are changed. With the four replacements that `CHANGES-NOTE-C.md` lists, my copy becomes the final tex, byte for byte.

**The PDF.** I compiled the final tex in a temporary folder, with the clock set to the creation date of the PDF (17:45:30 UTC). The result is the PDF in `papers/`, byte for byte. There are no LaTeX warnings, no overfull boxes and no undefined references. I looked at the pages with the four places.

**The four places.**

1. *Line 81, "applied to the indicator function of D x {1}, gives (ii)".* True, also with the constant. For f = 1_{D x {1}} we have f^2 = f, and the norm of f is the norm of 1_D. The proof of Proposition 7.1 in GS08 gives the lower bound sqrt(m/12) for the norm of f times the Riesz product. With m = k this is ||1_D|| >= sqrt(k/12), and the step to the complement gives sqrt(k/48), as in Section 4 of the note. The case a_i + a_i = a_l + a_m with l different from m, which GS08 leave out, does not occur here, by the argument of O1. The old words "with another constant" were mine (R2); after O1 they were wrong. New test: `audit-note-C/t7_final_gs08.py` follows the proof of GS08 step by step for 1380 random violating tuples in 10 groups; all assertions passed.
2. *Abstract, "at least sqrt(k/48)".* True. It is Theorem 1(ii), for k >= 3 as in the definition.
3. *Provenance, the new sentence.* True as far as the files show. The estimate in Section 4 is due to me (`AUDIT-BYPRODUCTS.md`, Section 3.1, and O1). The writer's check is recorded in `CHANGES-NOTE-C.md`, and the program `checks-note-C/check_section4_final.py` gives the same output again.
4. *Label [HP78a].* Correct. All citations are changed, no [HP78] is left, and the paper on P010 uses the same two labels.

**The replacement (B) of Section 13.** It is not necessary. If the coordinator prefers it, I accept it, too: `audit3/note-5aa6b120-with-replacement-B.tex` (`92443852...`) differs from the final tex only in the sentences printed there, and they agree with Sections 0 to 13. It would need a new PDF.
