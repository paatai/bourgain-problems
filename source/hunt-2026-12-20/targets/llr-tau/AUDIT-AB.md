# Hostile audit of P217 (llr-tau), part AB

22 December 2026. Auditor: an AI worker with no part in finding the proof. I did not open BLIND.md or AUDIT-C.md. The constructor's NOTE.md,
which I read at the end, reports the verdict of AUDIT-C.md in one line.

This part covers Theorem A (subgroups of SL(2,C)), its two corollaries, Theorem B (all n, conditional on a preprint), the reading of the
question, and the literature and credit for the whole file. Theorem C is audited by someone else, and this verdict does not cover it.

*Version audited.* CONSTRUCTOR.md changed twice while I worked: at 09:22 UTC (Section 12 added) and at 10:07 UTC (Section 13 added). This report
is about the version of 10:07 UTC (1340 lines, md5 0d404059bd690d9d21518fc430fb077c). I compared the versions line by line. Sections 3, 4 and 6
did not change, and in Section 5 only a pointer was added. "The paper" is papers/p217-long-lubotzky-reid-property-tau.tex in the version of 10:12
UTC (md5 02feb2a4228225d094d75af86df69929). I read its introduction, remarks, credits and references, not its proofs.

**Result.**

- Theorem A: **VALID**. Neither the statement nor the proof needs a change.
- Corollary A1 (the conjecture for n = 2) and Corollary A2 (PSL(2,C)): **VALID**.
- Theorem B: **VALID as a conditional statement**. It rests on an unrefereed preprint, so it cannot settle the question by itself.
- The text on novelty and credit, in the file and in the paper: **minor fixes are needed before publication** (Section 6.2).
- Literature: I found no earlier proof of the conjecture, and no earlier statement that it is solved.

---

## 1. Claim as stated

"The conclusion" for a group Γ means: Γ has normal subgroups N_1 ⊃ N_2 ⊃ ... of finite index with ∩_j N_j = {1}, and Γ has property τ with
respect to {N_j}.

> **Theorem A.** Let Γ be a finitely generated subgroup of SL(2,C) that is not virtually solvable. There are primes p_1 < p_2 < ... and
> surjective homomorphisms ρ_j: Γ → SL(2,F_{p_j}) such that the subgroups N_j = ker ρ_1 ∩ ... ∩ ker ρ_j have the following properties.
> 1. N_1 ⊃ N_2 ⊃ ..., each N_j is normal of finite index in Γ, and Γ/N_j ≅ SL(2,F_{p_1}) × ... × SL(2,F_{p_j}).
> 2. ∩_j N_j = {1}.
> 3. Γ has property τ with respect to {N_j}.

> **Corollary A1.** Let Γ be a f.g. subgroup of GL(2,C) whose Zariski closure G is semisimple. Then the conclusion holds for Γ.

> **Corollary A2.** The conclusion holds for every f.g. subgroup Γ̄ of PSL(2,C) that is not virtually solvable.

> **Theorem B (conditional on [BB26], Theorem 3.1).** Let n ≥ 1 and let Γ be a finitely generated subgroup of GL(n,C) whose Zariski closure is
> semisimple (connected or not). Then Γ has normal subgroups N_1 ⊃ N_2 ⊃ ... of finite index with ∩_j N_j = {1} such that Γ has property τ with
> respect to {N_j}.

[BB26] is Becker-Breuillard, arXiv:2608.00755v1. Theorem C is the statement of Theorem B without the condition.

---

## 2. Does it answer the sheet's question?

| Sheet (problems/p217-long-lubotzky-reid-conjecture/problem.tex) | Theorem |
|---|---|
| "any finitely generated subgroup Γ of GL(n, C) with semi-simple Zariski closure has a co-final (nested) L = {N_i} of finite index normal subgroups for which Γ has property τ with respect to L" | Theorems B and C: the same statement for all n, nested and co-final. Theorem A and Corollary A1: the case n = 2. |
| "It seems reasonable to believe that moduli q = p^n and the proof of our theorem may provide an approach." Question: "... via moduli p^n". | Not used. The quotients are products of groups over F_p for different primes p. |
| "What remains": "Γ ≤ GL_n(C) with transcendental entries." | Covered. |

**Yes, for the conjecture. No, for the route through p^n.** That route is a proposal for a method, not a part of the conjecture. The paper now
says this in its introduction.

*The sources.* The quotations in Section 1.1 agree with the published texts: Long-Lubotzky-Reid (LLR), J. Topol. 1 (2008), p. 157;
Bourgain-Gamburd, C. R. Acad. Sci. Paris 346 (2008), p. 621; Bourgain-Gamburd, J. Eur. Math. Soc. 11 (2009), p. 1059.

*The reading in Section 1.2 is the strongest natural one.*
- LLR define "co-final" on p. 152 as trivial intersection. The other usual meaning (every subgroup of finite index contains some N_i) is excluded
  by this definition. It would also make the conjecture false: for a free group it would give property τ for all subgroups of finite index, and a
  free group maps onto Z.
- "Nested" is in brackets in the conjecture. The theorems prove it. If one reads it as optional, the kernels of the single maps ρ_j already
  suffice, and Lemma 2 is not needed.
- LLR define τ by the vertex boundary, with the factor 1 − |A|/n. The proof gives exactly this inequality, for every finite symmetric generating
  set. The N_j do not depend on the generating set. Only the constant does.
- Closures that are not connected are allowed. The case of a finite Γ is treated separately and correctly.
- LLR also call it "quite possible" that their Theorem 1.2 and Proposition 3.1 hold for every f.g. subgroup of SL(2,C) that is not virtually
  soluble (p. 157). This is Theorem A, with nestedness in addition.

*What stays open in general, and is not claimed.* Property τ for all congruence quotients (Question 4 in Salehi Golsefidy-Varjú, due to
Lubotzky). For groups with transcendental entries: a uniform gap modulo all powers p^n of one prime, and products over primes that are not very
sparse. For special groups this can follow from known results. Example: Γ_t of step 24. Map t to a unit of Z_p that is transcendental over Q.
Then Γ_t embeds in SL(2,Z_p), its subgroup SL(2,Z) maps onto SL(2,Z/p^n), and Selberg's theorem gives property τ for the kernels modulo p^n.

*The sheet needs a correction.* It says that the remaining case "seems to reduce to p-adic spectral gap for non-algebraic dense subgroups, which
is open". The conjecture lets us choose the family. The choice of a very sparse sequence of different primes avoids that question.

---

## 3. Step-by-step check

Every step was read at least three times. "OK" means that I checked the argument and the constants and found nothing to change.

### 3.1 The quoted theorems

1. **Breuillard-Gamburd, Corollary 1.1 (used for Theorem A). OK.**
   - Quoted correctly from arXiv:0911.3022v1. I also read the authors' final version of the article (GAFA 20 (2010), 1201-1209). Its Theorem 1.1
     and Corollary 1.1 are word for word the same. The Springer page itself was not accessible to me.
   - Constants: c depends neither on the generating set nor on its size. The generating set may contain 1. For given c the number of exceptional
     primes below X is at most X^{ε(c)}, with ε(c) → 0. The definition has the strict inequality |X| < |G|/2; step 10 repairs this correctly.
   - I read the proof there and saw no problem. I did not derive it again.
   - The uniformity in the number of generators is not needed, because this number is fixed once Γ and S are fixed. Remark 4.3 needs only pairs.
   - Two other published routes to the same input: Breuillard-Lubotzky, arXiv:1807.03879, Theorem 3.5 (a set of primes of density one, which is
     enough by Lemma 4); and Bourgain-Gamburd, Ann. of Math. 167 (2008), Theorem 3 (generators with logarithmic girth), with a count of the
     specializations that keep the girth.
2. **Becker-Breuillard, Theorem 3.1 (used for Theorem B). Quotation OK, hypotheses met, but unrefereed.** The quotation agrees with p. 9 of the
   preprint. The proof there uses a second preprint (arXiv:2512.15364) and a paper of the same authors that is cited as "in preparation". I did
   not check that proof.
3. **Nori, Theorem B, Theorem C, Lemma 3.5, Remark 3.6(v); Giudici, Theorem 2.2. OK.** Nori was compared with images of the pages.

### 3.2 The five lemmas (Section 3)

4. **Lemma 1 (expansion and gap). OK.** In (a) the computation gives (2h/k)² ≤ 8(1−λ), so 1−λ ≥ h²/(2k²), for either sign of λ. The lower end of
   the spectrum is at least −1+2/k because 1 ∈ S_1. In (c), ‖sf−f‖² = 2|sA∖A| and ‖f‖² = |A|(1−|A|/|Q|), so the inequality is the one in LLR's
   definition.
5. **Lemma 2, surjectivity. OK.** A common non-trivial quotient R of Q_{j−1} and H_j would have |R| ≥ 1+d_j² > Π_j ≥ |R|.
6. **Lemma 2, gap. OK.** This is the heart of the proof.
   - The eigenspaces on V are invariant under H_j and contain no non-zero vector fixed by H_j. So their dimension is at least d_j.
   - The trace bound uses only the gap of the factor H_j: d_jλ^{2q} ≤ 2Π_j ≤ d_j^{1/2}, by (iii). With |H_j| ≥ 17 the choice of q gives 2q ≤
     2log|H_j|/κ, and then |λ| ≤ exp(−κ/(4B)).
   - On U the operator is the one of step j−1. The bound on V does not use the constant of step j−1. So the constant does not get worse as j
     grows. This was the point where I most expected an error.
   - For j = 1 only (i) is used.
7. **Lemma 3 (subgroups of finite index). OK.** ‖f‖² ≤ ½δ²(m_1²+L²/κ_1). The normality of Γ_1 is used, and it holds in all applications.
8. **Lemma 4 (specializations). OK.** Nullstellensatz for A[1/b] ⊗ Q, then primes that split completely.
9. **Lemma 5 (subgroups of SL(2,F_p)). OK.** The preimages of A_4, S_4 and A_5 have orders 24, 48 and 120. For the other maximal subgroups the
   second derived group of the preimage is trivial. The case p = 5 is included.

### 3.3 Theorem A and its corollaries (Section 4)

10. **Steps 1 and 2. OK.** The image has at least 121 elements and a non-trivial second derived group, so it is everything by Lemma 5. For |X| =
    |G|/2 one point is removed, and c(|X|−1)−1 ≥ (c/2)|X| holds exactly when |X| ≥ 2(1+c)/c. This is guaranteed by |G| ≥ 4(1+c)/c.
11. **Step 3. OK.** For p ≥ 7 we have p ≤ ((p−1)/2)², so B = 6 works.
12. **Step 4. OK.** At least c′X/log X primes are available, and at most X^{1/2} of them are exceptional. The later choices do not change the
    constants c, k and κ. (Condition (iii) for j = 1 forces p_1 ≥ 11. So "p_j ≥ 7" has no effect. This is harmless.)
13. **Step 5. OK.** The element h_j survives in the j-th factor, so the intersection is trivial. Lemma 2 gives the norm bound exp(−κ/24) for
    every j, and τ holds with the constant 1 − exp(−κ/24).
14. **Remark 4.3 (two generators suffice). OK.** A gap at the upper end of the spectrum is enough there, because 1 ∈ S_1 controls the lower end.
15. **Corollary A1. OK.** The elements h_j run over all of Γ∖{1}, not only over Γ ∩ SL(2,C). The kernels are taken on Γ, so they are normal in Γ.
    Lemma 3 transfers the gap.
16. **Corollary A2. OK.** Since the N_j are nested, the sign in g ∈ ±N_j can be chosen independently of j.

### 3.4 Theorem B (Sections 5 and 6)

17. **5.1 and 5.2 (reduction to G^0, split model over Z, the maps η_α). OK.**
18. **Lemma 6, (F1)-(F5). OK.** (F2) and (F3) hold for every isogeny type. The degree bound in (F4) does not depend on p.
19. **Lemma 6, new item (F6) in 13.3. OK.** It is used only for Theorem C. I checked the cited pages of Steinberg's lectures (17, 21, 44, 45, 47) and
    the definitions in Breuillard-Green-Guralnick-Tao (pp. 11, 25, 48).
20. **Lemma 7 (a proper subgroup lies on a hypersurface of bounded degree). OK.** The three cases are exhaustive. In Case 3, p does not divide
    |ρ_{i_0}(H)|: an element of order p would lift to an element x ∈ H of p-power order, hence x^p = 1, and such x act trivially on 𝔤_{i_0,p}.
    The number M_0 = Nq_0 is fixed before D and m. So there is no circular choice of constants.
21. **5.5 (the ring A, formula (5.3), the subgroup Γ_1), Lemma 8. OK.** The kernel of r_φ is normal in Γ, and (5.3) identifies it on Γ_0.
22. **Proposition 9. OK.** Lemma 2 is used with B = 2d_G, then Lemma 3, then Lemma 1(c).
23. **Section 6. OK.** H_p is dense in the sense of [BB26] because M_Bp^{d_G−1} < (p−1)^{d_G}/2^{N−1} for large p. The generating set contains 1,
    as the preprint requires. Condition (UG) follows from Lemma 4 for the element a_1b.

### 3.5 The examples: what was open before?

24. **Γ_t = ⟨SL(2,Z), diag(t,1/t)⟩, t transcendental (1.3(c)).** The argument in the file is right: Γ_t is not isomorphic to a f.g. linear group
    over a number field, because it contains a free abelian group of infinite rank. But Γ_t was not an open case. It contains SL(2,Z), and
    SL(2,Z) maps onto SL(2,Z/p_1⋯p_j) with property τ (Selberg). LLR, Proposition 2.1, lifts this to Γ_t for the kernels of reductions with
    different primes and different values of t. This is the argument of LLR, Proposition 4.1. I found this before I saw Section 12, which now
    makes the same correction.
25. **Section 12, items 1-4, and Remark 19 of the paper (groups with a dense f.g. subgroup with algebraic entries). OK.** The sources say what is
    claimed, and the proof of the remark is correct.
26. **The new example: Γ_{a,b}, generated by (1 1; 0 1), (1 0; b 1) and diag(a,1/a), with a and b algebraically independent (Section 12, item 2;
    Remark 20 of the paper). NOT PROVED as stated.** Remark 20 proves three facts correctly: (1) Γ_{a,b} is not isomorphic to a linear group over
    a number field; (2) no conjugate of Γ_{a,b} contains a Zariski dense subgroup with algebraic entries; (3) Γ_{a,b} does not have property (T).
    - Fact (2) concerns the given matrices. But the conclusion of the conjecture depends only on the abstract group, as the paper itself says. So
      (2) would be needed for every faithful representation with semisimple closure.
    - The gap is real. Put s = a², R = Z[s,1/s], and let K_β be the group generated by all (1 x; 0 1) and (1 0; βx 1) with x ∈ R. For β = b it is
      the free product of these two abelian groups. Replace b by 4. This gives a surjection Γ_{a,b} → Γ_{a,4}. It is injective exactly when K_4
      is still the free product. In that case Γ_{a,b} is isomorphic to a group that contains a subgroup of finite index of SL(2,Z), and the
      conjecture for it follows from Selberg's theorem, as for Γ_t.
    - I could not decide whether K_4 is the free product. A computer search found no relation (4.3).
    - No theorem is affected. The sentences "An example outside of all three classes" (Section 12) and "There are groups that belong to none of
      these classes" (paper, introduction) must be restricted to the given matrices, or proved for the abstract group.

### 3.6 Section 13

27. **Nothing in Section 13 changes Theorem A, the corollaries or Theorem B.** The quotations from Salehi Golsefidy-Varjú (Proposition 7),
    Breuillard-Green-Guralnick-Tao (Proposition A.1, Theorem 8.1), Breuillard's survey (Proposition 3.1, Section 4.15) and Longo-Salehi Golsefidy
    (p. 32) agree with the sources. The remark about δ in 13.5 is correct: the value in Section 4.15 of the survey is larger than the argument
    there allows.
28. *Outside of my task:* 13.9 asks for a reader of 13.4 and 13.6 other than the auditor of Theorem C. I read 13.3-13.7 once, line by line,
    taking the results of Section 7, Step 2 as given, and found no error. This is not an audit of Theorem C.

---

## 4. Computations rerun

All programs and outputs are in audit-ab/. They use one core.

### 4.1 Lemma 2, own code (lemma2_check.py)

The free group on two generators is mapped onto H_1 × H_2. H_1 is a small group (Z/2, Z/3, S_3, Q_8), and H_2 = SL(2,F_p), generated by (1 1; 0
1) and (1 0; t 1). The prime p is the first one for which hypothesis (iii), (p−1)/2 ≥ 4|H_1|², holds. For H_1 itself (iii) fails, because H_1 has
non-trivial representations of dimension 1. So the test concerns the induction step from H_1 to H_1 × H_2, which is the content of the lemma. The
norm on V is computed on functions that transform by a character under right multiplication by the matrices (1 x; 0 1); three characters suffice.
The constructor's program works with all functions on the product, so the two methods are different.

| H_1 | p | values of t | largest norm on a factor | norm on V | bound exp(−κ/(4B)) |
|---|---|---|---|---|---|
| Z/2 | 37 | 1, 2, 5, −1 (6 cases) | 0.8913 to 0.9658 | 0.8917 to 0.9735 | 0.99277 to 0.99772 |
| Z/3 | 73 | 1, 5, 7 (4 cases) | 0.9034 to 0.9736 | 0.9034 to 0.9736 | 0.99330 to 0.99817 |
| S_3 | 293 | 1, 5, 7 (3 cases) | 0.9034 to 0.9668 | 0.9042 to 0.9668 | 0.99296 to 0.99758 |
| Q_8 | 521 | 3 | 0.9153 | 0.9153 | 0.99374 |

- The lemma holds in all 14 cases. The trace inequality and (3.1) were also tested for all exponents up to the one in the proof, in 13 of the 14
  cases, without a violation. |Q|μ^{*2q}(ker ψ_2) is close to |H_1|, and the proof needs at most 2|H_1|.
- 120 random generating pairs in SL(2,37), combined with Z/2: no violation. The norm on V exceeds the larger factor norm by at most 0.0245. So
  the norm on V really can be larger than on both factors, and the lemma is not empty.

### 4.2 The tables in Section 10

- Table (a): all 12 rows reproduced by a different method (crosscheck_table10a.py). The largest deviation is 4.6·10^{−5}, which is rounding.
  Hypothesis (iii) fails in all 12 rows. So the table tests the trace inequality, not the lemma. The file now says so (13.9).
- Table (b): all 10 primes agree in minimum, median, 90% quantile, maximum and position of the maximum (crosscheck_table10b.py).
- The constructor's scripts give the same output again. quotecheck.py on the current file: 35 quotations found, 2 partly, 3 not. I looked at
  these five. Two are not quotations from the literature. The other three are interrupted by an inserted word, a page header or a scanning error,
  and are correct.

### 4.3 Search for relations in K_β (example_relations.py; see step 26)

Write u(x) = (1 x; 0 1) and v(z) = (1 0; z 1). The question is whether an alternating product of matrices u(x) and v(βy), with all x, y ∈
Z[s,1/s] different from 0, can be 1. The length is the number of factors. The ranges of coefficients and exponents are in example_relations.py.
Every relation found was verified in exact arithmetic.

| Search | β = 1 | β = 2 | β = 3 | β = 4 | β = 5 | β = 6 |
|---|---|---|---|---|---|---|
| u(p)·v(βy)u(q)v(βy′)·u(−p) = v(βy′)u(q)v(βy), of length 8; y, y′, q small, p arbitrary | 3548 | 1016 | none | none | none | none |
| the same with larger y, y′, q | - | - | none | none | stopped by the time limit | - |
| u(x_1)v(βy_1)⋯u(x_4)v(βy_4) with x_1, x_3 arbitrary and the other six entries with at most two terms | 360820 | 4972 | none | none | none | - |
| all products up to length 14 (up to length 16 for β = 4, 5) with 8 possible values of x and of y | - | shortest: length 6 | shortest: length 6 | none | none | - |
| the same with 24 or 26 possible values, up to length 8 (up to length 10 for β = 4, 5) | - | shortest: length 6 | shortest: length 6 | none | none | - |

The first relation for β = 3 comes from an element of finite order: (u(−1)v(3))³ = 1. So it is possible that Γ_{a,b} → Γ_{a,4} is injective. A
search cannot prove this.

---

## 5. Literature check

### 5.1 Is the conjecture already proved somewhere?

**I found no proof, and no statement that it is solved.** The constructor's list has 196 citing works, most of them judged by title. I opened
about 35 more of them, including every one with an arXiv version that cites Avni-Gelander or Becker-Breuillard, except one paper of Bradford and
Sisto. I also compared the lists of works citing LLR in Semantic Scholar (30), zbMATH (10) and OpenCitations (9). They contain a few works that
are not in the OpenAlex list; I opened two of them (arXiv:math/0701361 and arXiv:1712.00434). Among the 116 downloaded texts (the constructor's
and mine), only the two papers of Bourgain and Gamburd mention the conjecture, apart from LLR itself. Queries in the local arXiv index (box
spaces, profinite actions with spectral gap, chains of finite-index subgroups, transcendental entries; papers since June 2024 on Cayley graphs
and super-approximation) and six web searches gave nothing.

*Closest results.*
- Avni-Gelander, arXiv:2510.03492, Theorem 1.5(3), already in version 1 of 3 October 2025. With it, the conclusion for connected and simply
  connected closures follows from Lemma 2 in a few lines. The authors do not mention τ, LLR, or co-final families.
- For n = 2 the same holds for Breuillard-Gamburd (2010). So Theorem A has been within reach since 2010. I found nobody who says so.

*Equivalent formulations.* A nested co-final family with τ is the same as a box space of Γ that is an expander, and the same as a free profinite
translation action of Γ with spectral gap (Abért-Elek, arXiv:1005.3188). I searched under these names too. The paper could mention them.

### 5.2 Cases that were known

- Number fields: Bourgain-Gamburd 2008/2009 (Zariski dense subgroups of SL_d(Z), moduli p^n), Varjú, J. Eur. Math. Soc. 14 (2012), Theorem 1
  (certain subgroups of SL_d(O_K), square-free moduli), Salehi Golsefidy-Varjú, GAFA 2012, Corollary 6, and Salehi Golsefidy,
  "Super-approximation, I", Theorem 2.
- Kleinian groups of finite co-volume with an arithmetic Fuchsian subgroup: LLR, Proposition 4.1.
- Some groups with transcendental entries: groups with property (T), such as EL_n(R) for n ≥ 3 and a f.g. ring R (Ershov-Jaikin-Zapirain, Invent.
  Math. 179 (2010), Theorem 1.1); SL_d(Z[x_1,...,x_k]), d ≥ 3 (Kassabov-Nikolov, arXiv:math/0502112, Theorem 5); and groups with a dense f.g.
  subgroup with algebraic entries (step 25).

### 5.3 From co-final to nested: the problem with intersections

It was a known question whether τ passes from normal subgroups to their intersections. This is the reason why Lemma 2 is needed, and the paper
should say so.
- Lubotzky-Żuk, "On property (τ)", Question 1.14: "We do not know the answer even if L = {N_i} is a family of normal subgroups."
- Abért-Elek, arXiv:1005.3188, Corollary 9: the answer is no for subgroups that are not normal; for normal subgroups "the question is still
  open".
- A. Ferudun, Zenodo 10.5281/zenodo.23137155 (4 October 2026; AI-assisted, unrefereed): no for normal subgroups too. The file says "not read by
  me". I read it. Given Kassabov's theorem on symmetric groups, which it quotes, I found no error. By its Corollary 3 this happens also with
  trivial total intersection. So Lemma 2 needs some hypothesis, and there is no conflict with it.

### 5.4 Earlier results close to Lemma 2

I did not find the lemma itself, that is, a gap that is uniform in the number of factors for a very sparse sequence. It is an easy variant of a
standard argument. The nearest results:
- Breuillard-Green-Guralnick-Tao, J. Eur. Math. Soc. 17 (2015), Proposition 8.4: two groups without common simple factors, with bounds on the
  number of factors and the rank. The first case of its proof ("Suppose first that |G_2| ≤ |G_1|^{β/5}") is the argument of Lemma 2 for two
  factors.
- Salehi Golsefidy-Srinivas, "Random walks on direct products of groups" and "Random walk on group extensions" (Trans. AMS 378 (2025)): two
  factors of comparable size.
- Sabatini, arXiv:2606.03801, Theorem 1.1: quasirandom groups in general. A very sparse product is not quasirandom with a fixed exponent, so this
  theorem does not contain Lemma 2.

### 5.5 Credit for each step

| Step | Credit | In the paper? |
|---|---|---|
| Products of different primes as a way to a nested family | **LLR, p. 156**: work of Bourgain, Gamburd and Sarnak "extends some of [3] to products of primes, and may yet eventually lead to a co-final nested family"; LLR, Proposition 4.1; Salehi Golsefidy-Varjú, Corollary 6 | **the remark of LLR is missing** |
| Question about intersections | Lubotzky-Żuk, Abért-Elek, Ferudun (5.3) | **missing** |
| Lemma 1 | discrete Cheeger inequality | yes |
| Lemma 2 | Goursat; Sarnak-Xue; Bourgain-Gamburd; nearest results in 5.4 | method yes, **nearest results missing** |
| Lemma 3 | standard; compare LLR, Proposition 2.1 | not needed |
| Lemma 4, Lemma 5 | Nullstellensatz and Chebotarev; Dickson | yes |
| Theorem A, main input | Breuillard-Gamburd | yes |
| Kernels on Γ and a subgroup of finite index with nice images (5.5) | the same device in Lubotzky-Meiri, arXiv:1107.3666, Proposition 3.7, for Γ ≤ GL_n(Q); the sheet cites it | **missing** |
| Lemmas 6, 7 | Nori; for SL_d Bourgain-Gamburd 2009, p. 1058 | yes |
| Theorem B, main input | Becker-Breuillard | yes |
| Theorem C, main step (Proposition 10) | Avni-Gelander, Theorem 1.5(3) | yes, clearly |
| Theorem C, small mass on subvarieties (Section 7, Step 1) | Bourgain-Gamburd 2009, Corollary 1.1; Breuillard's survey, Theorem 7.2; the deduction from a gap modulo p is Remark (d) on p. 3 of [BB26] | the last one is missing |

What is new, as far as I can see: the combination of a new specialization for every prime with very sparse products, which gives nested and
co-final families for transcendental entries; and, for general n, the extension to all isogeny types and to closures that are not connected.

### 5.6 A cited conjecture that is false as written

Sections 8.2 and 8.4 and the paper ("What is not covered") cite Conjecture 2.25 of Lubotzky's survey (arXiv:1105.2389) as an open stronger
question. It assumes only that the connected component of the closure is perfect. Longo-Salehi Golsefidy, arXiv:1908.07014, Section 1.2: "It
turns out that this conjecture is false in this generality (see [SGV12, Example 5])". Question 4 of Salehi Golsefidy-Varjú, for semisimple
closures, is not affected.

### 5.7 Limits of this search

Google Scholar refused access, and I had no full-text search over all of the literature. I did not open: Bourgain's survey "Around the
sum-product phenomenon" (only its abstract), the paper of Bradford and Sisto, a paper of White (J. London Math. Soc. 2013) and his dissertation,
and some works on 3-manifolds that cite LLR. Talks and theses were not covered.

---

## 6. Verdict

**Theorem A: VALID. Corollaries A1 and A2: VALID. Theorem B: VALID as a conditional statement.** The text around them needs the minor fixes in
6.2.

Theorem A alone settles n = 2 from one refereed input. The full conjecture needs Theorem C. Theorem B should not be used to support the status of
the sheet.

### 6.1 The three most serious issues

1. **Novelty is overstated in one place, and some credit is missing.** The claim that Γ_{a,b} lies outside of all known classes is proved only
   for the given matrices, not for the abstract group (step 26). LLR's own remark on products of primes, the known question about intersections,
   and the nearest results to Lemma 2 are not cited (5.3-5.5).
2. **Theorem B depends on work that nobody has refereed:** the preprint [BB26], a second preprint, and a paper "in preparation".
3. **The route in the title of the sheet, moduli p^n, is not used.** The proof does not settle whether that route works for every Γ. The sheet
   must say this, and its remark on the p-adic spectral gap must be corrected (Section 2).

### 6.2 Fixes

Needed before publication:
1. Γ_{a,b} (Section 12, item 2; introduction and Remark 20 of the paper): add "for the given matrices and their conjugates; we did not examine
   other faithful representations", or prove more.
2. Cite LLR, p. 156, for the idea of using products of primes.
3. Cite Lubotzky-Żuk, Question 1.14, Abért-Elek, Corollary 9, and Ferudun for the question about intersections. Replace "not read by me" in 8.4.
4. After Lemma 2, name the nearest results (5.4).
5. Conjecture 2.25 (8.2, 8.4, paper): say that it is false as written, or cite only Question 4 of Salehi Golsefidy-Varjú.
6. Cite Lubotzky-Meiri, Proposition 3.7, for the device in 5.5.
7. The sheet: correct the remark on the p-adic spectral gap. The paper (introduction and "What is not covered"): write that a gap modulo all
   powers of one prime is open in general. For some groups with transcendental entries known results settle it: for Γ_t (Section 2), and for all
   groups with property (T).

Optional:
8. For property (T) cite Ershov-Jaikin-Zapirain directly. Lubotzky's Theorem 2.6 is stated for free rings; the general case follows by passing to
   quotients. Add Kassabov-Nikolov, Theorem 5.
9. Update 2.1 and doubt 6 in Section 9: the final version of Breuillard-Gamburd has the same statement.
10. Cite Remark (d) of [BB26] in Section 7, Step 1, and Varjú 2012, Theorem 1, among the number field cases.
11. Merge Sections 12 and 13 into the text. At present Section 1.3(c) still presents Γ_t as an example of an open case, with a pointer to the
    correction.

Already corrected by the constructor during the audit: Γ_t; the number field results of Bourgain and Gamburd; groups with property (T); Lemma 7
for SL_d; the status of Avni-Gelander; the meaning of table 10(a); the remark on the route through p^n in the paper.

### 6.3 Public text for the sheet, if Theorem C is confirmed too

> **Proof claimed on 22 December 2026 (written and checked by AI, not yet by a human expert):** every finitely generated subgroup Γ of GL_n(C)
> with semisimple Zariski closure has normal subgroups N_1 ⊃ N_2 ⊃ ... of finite index with trivial intersection such that Γ has property (τ)
> with respect to {N_j}, as Long, Lubotzky and Reid conjectured. Each N_j is the intersection of the kernels of j reductions of Γ modulo
> different primes p_1, ..., p_j from a very sparse sequence. The route through the moduli p^n suggested by Bourgain and Gamburd is not used, and
> this proof does not settle whether it works for every Γ. The conjecture was known for groups over number fields (Bourgain-Gamburd for Zariski
> dense subgroups of SL_d(Z); Salehi Golsefidy-Varjú; Salehi Golsefidy) and in some special cases with transcendental entries. The main step of
> the general case, a uniform spectral gap for most reductions modulo p, is due to Avni and Gelander (arXiv:2510.03492) when the closure is
> connected and simply connected.
