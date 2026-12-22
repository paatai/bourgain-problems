# AUDIT: P003 (basis-rnp), Theorem A of CONSTRUCTOR.md

- Date: 22 December 2026. Auditor: AI referee, separate from the constructor. No git command was run and nothing was sent to anybody outside the project.
- **Audited version:** `CONSTRUCTOR.md` as I read it at 10:28 UTC (file time 09:53, 172 lines), sha256
  `df3b1a46ac10630f1f36da0f28354d15ab01c1345b46fd57eb49d8d0539395c9`. Copy: `audit/CONSTRUCTOR_reviewed_df3b1a46.md`. Line numbers below refer to this copy.
- The file changed twice while I worked: sha256 `dd82c49fc97d434102968ab46c55a700dd8703d86e25e562c7e3052e0470790b` (10:32 UTC) and
  `a67894e60949a1fc3726c96c858baaa6d8e25504a93974bcdc23fb14dbe2d36f` (10:51 UTC, still current at 11:06 UTC; copy: `audit/CONSTRUCTOR_later_a67894e6.md`).
  Theorem A and its proof are the same there, except for a clearer notation paragraph at the start of Section 4 and one deleted remark in (4.5).
  So the verdict on Theorem A applies to these versions too. They also contain a new Theorem B. **Theorem B is not part of the claim that I was asked to audit** (see Section 9).
- My files: `audit/check_bookkeeping.py` with `.out`, `audit/check_lemma5_later_version.py` with `.out`, `audit/THEOREM_B_first_check.md`, downloads in `audit/refs/`.
- I did not read `BLIND.md` or the folder `audit-B/`, which other workers wrote at the same time.

## 0. Summary

**Verdict: VALID WITH MINOR FIXES.** I found no error and no gap in the proof of (a) or (b). The fixes concern the text, the credits and one constant.

**What it settles.** Theorem A(b) answers Bourgain's question with "yes" for the real Banach spaces without finite cotype, and for no other class. P003 stays open.

**The three most serious issues.** None is an error in the proof.

1. **The new device is not needed, and the text suggests that it is.** Lines 16-18 say that the auxiliary space cannot be chosen when D is known. It can: D_p is known
   before E_{p+1} is fixed, so the auxiliary space of D_p can be put into S_{p+1}, one step later. Then (b) follows from Bourgain's Lemma 20 and one remark of
   Girardi and Johnson, without the finite list of complements (Section 4). The statement (b) seems to be new, but it is a short modification of two known arguments,
   and it should be presented as such.
2. **Scope and credit.** Nothing is proved for spaces of finite cotype. (a) is a special case of a stronger published result, Proposition 5 of Girardi-Johnson, which
   also contains all Banach lattices. The list of open cases in Section 5 (line 170) omits the lattices. It also uses theorems of Wessel and of Ghoussoub-Maurey that
   we know only from quotations in other papers, and it does not say so.
3. **Small slips in the text.** A constant 5 must be 6 (line 72), the normalisation of the maps J_q is not stated, the existence of the set C is not explained (line 98),
   a working note "(sic: …)" was left in (4.5), and the restriction to real scalars is easy to lose in a public statement.

## 1. Claim as stated

> **Theorem A.** Let X be a Banach space which contains the spaces l_infty^n uniformly (equivalently: X has no finite cotype).
> (a) If X fails the PCP, then X has a subspace with a Schauder basis which fails the PCP.
> (b) If X fails the RNP, then X has a subspace with a Schauder basis which fails the RNP.

Real scalars (line 3). The text credits (a) to Girardi and Johnson and claims (b) as new.

## 2. Does it answer the sheet's question?

| Sheet P003 = Bourgain, Studia Math. 67 (1980), p. 136 | Theorem A(b) |
|---|---|
| "PROBLEM 1. If every subspace of X possessing a Schauder basis possesses the RNP, then need X also possess it?" | If X **contains ℓ_∞^n uniformly** and fails the RNP, then X has a subspace with a Schauder basis which fails the RNP. |
| every Banach space X | only spaces without finite cotype, real scalars |

I compared the quotation with the page image; it is exact. Bourgain adds: "To the best of my knowledge, this problem is still open."

- **Answered:** the question for all real X without finite cotype, separable or not. The answer is "yes" there.
- **Not answered:** every X of finite cotype, and so the problem itself. The direction of the claim is right: it is the contrapositive of Bourgain's question.
- In Bourgain's paper the proof of the decomposition theorem has two cases (p. 140): I. X fails property (*), now called CPCP; II. X has (*) and fails the RNP.
  For spaces without finite cotype, case I was known by Girardi-Johnson. The new part of (b) is case II.
- Case II is not empty. By the note added in proof on p. 147 (negative answer to his Problem 2) there is a space E with (*) and without the RNP. The space E ⊕ (Σ ℓ_∞^n)_2
  fails the RNP and has no finite cotype. It also has (*): the second summand is reflexive, so one can first cut the projection of a convex set to it with a small slice, and then use (*) in E.

**Suggested label.** Literature status: stays **OPEN**. Project disk: **partial** (half red, half green). The sentence is in Section 8.

## 3. Step-by-step check

### Facts from the literature (lines 21-29)

1. **(F1), OK.** James' distortion argument gives (1+ε)-copies of ℓ_∞^N for all N. A subspace of ℓ_∞^{n(k+1)} of codimension ≤ k contains a unit vector supported in each of n
   disjoint blocks of k+1 coordinates, so it contains ℓ_∞^n isometrically. Every finite-dimensional Y is (1+ε)-isomorphic to a subspace of some ℓ_∞^m, so the constants
   2 and 3 hold with room. The same argument is in Girardi-Johnson, p. 212. The equivalence with "no finite cotype" is the Maurey-Pisier theorem (standard; I did not open that paper).
2. **(F2), OK.** Choquet's lemma; Lemma 1.3 of Rosenthal, Adv. Math. 70 (1988), with proof. It is used for K = C~ in (X**, w*), where the continuous functionals are the elements of X*, as needed.
3. **(F3), OK.** I checked it with a direct proof. For r > 0 let D_r be the set of all (1-λ)x_0 + λx_1 with x_i in K_i, λ ≥ r. If J is in cl D_r, then sup_J x* ≤ sup_{K_1} x* for
   all x*, so J is in K_1, a contradiction. So J has a slice that misses cl D_r, and its diameter is at most diam K_0 + const·r < e for small r.
4. **(F4), OK.** RNP ⇒ PCP: every bounded set is dentable (Bourgain, p. 135), and a slice is relatively weakly open. PCP ⇒ CPCP: by definition. Both are quoted in Girardi-Johnson, p. 212; compare Bourgain, Proposition 2.
5. **(F5), OK.** Bourgain, p. 135: the RNP is equivalent to the a.e. convergence of all uniformly bounded X-valued martingales on finite measure spaces.
6. **Separability and scalars.** Separability is used nowhere. The proof is written for real scalars. The complex case is not a formal consequence, but every step works
   with the usual changes (real parts in slices, complex nets, complex Auerbach bases, kernels of complex functionals).

### Section 1

7. **Lemma 1, OK.** For J = (q-1)n + r with 1 ≤ r ≤ n the partial sum is ((q-1)/n)·I + (1/n)Σ_{l≤r} w_l*⊗w_l. Its norm is at most (q-1+r)/n < 2. The basis of B is monotone by the
   definition of the norm |||·|||. ||w|| ≤ |||i(w)||| ≤ 2||w||, ||π|| ≤ 1 and πi = I, so W' = i(W) is complemented in B with constant 2.
8. **Lemma 2, OK.** The set of n-dimensional spaces is compact for the Banach-Mazur distance, so it has a finite 2-net. The constant 4 is 2 (net) times 2 (Lemma 1).
9. **Lemma 3, OK.** It is Bourgain's Lemma 18 (p. 144).

### Section 2: Lemma 4

10. **The projections P_p, OK.** (1) gives S_p ∩ (D_{p+1}+Y_{p+1}) = {0} and a projection of norm ≤ 1+e_p. The compositions are consistent and have norm ≤ 2. So P_{q+1}-P_q is a projection onto
    D_{q+1}+Y_{q+1} of norm ≤ 4. By (2), D_{q+1}+Y_{q+1} is a direct sum with projections of norm ≤ 2 and ≤ 3.
11. **Span and independence, OK.** I verified S_1+H_2+…+H_q = S_q + J_{q+1}(⊕_{i≠i(q)} W_i^q) by induction with an index shift: the pieces J_{q+1}(W_i^q) that H_q takes from Y_{q+1} are exactly the second
    sum in Z_{q+1}. So the H_q span X_0. They are independent because of step 12.
12. **The projection that kills H_{q+1}, H_{q+2}, …, OK.** R_q = P_q + T(P_{q+1}-P_q) is the identity on S_q and on J_{q+1}(⊕W_i^q). It kills D_{q+1} and J_{q+1}(C_i^{q+1}), by the definition of T; it kills
    J_{q+2}(W_i^{q+1}), which lies in Y_{q+2}, because P_{q+1} does; and it kills H_j, j ≥ q+2, for the same reason. So it is well defined on the algebraic sum, and ||R_q|| ≤ 2 + (3·3)·4 = 38.
13. **H_q is an ℓ_∞-sum, OK with a corrected constant.** With the normalisation ||z|| ≤ ||J_q z|| ≤ 3||z|| and ||w|| ≤ ||θw|| ≤ 4||w|| for θ: W_{i(q)} → D_q, the space H_q has distance ≤ 10·6 = 60 from the
    ℓ_∞-sum of the spaces W_i ⊕_∞ C_i. Each W_i ⊕_∞ C_i is **6-isomorphic** to B_i (upper constant 2, lower constant 3). The text says 5; that is the constant for the ℓ_1-sum. So H_q is 360-isomorphic to
    the ℓ_∞-sum of the B_i^q, which has a monotone basis. The constant does not depend on q, on m(q) or on N, and this is the only thing that matters.
14. **Basis constant of X_0, OK.** 38 + 360·76 = 27398.
15. **The cases q = 1 and q = 2, OK.** For q = 1 the second sum is absent, T = 0 and R_1 = P_1. For q = 2, Z_2 has only the spaces C_i^2, and H_2 takes the spaces J_3(W_i^2), i ≠ i(2), from Y_3.

### Section 3: proof of (a)

16. **Choice of A^x, OK.** Every weak neighbourhood of x meets A in a set of diameter > 2d, so it contains a point at distance > d from x. The finite set A^x exists because (B_{X*})^p is w*-compact.
    The index tree ("copies of points") is needed, since z_y depends on the path to y and not only on the point y. The text says so.
17. **Order of the choices, OK.** G_p, then F and d_p, then A^x, D_{p+1}, G', Y_{p+1}, S_{p+1}, G_{p+1}. (1) holds because D_{p+1} and Y_{p+1} are killed by G_p; (2) because Y_{p+1} is killed by G'.
    Here D_{p+1} is known before Y_{p+1}, as in Girardi-Johnson.
18. **X_0 fails the PCP, OK.** z_x is a weak limit of points z_y with ||z_y - z_x|| ≥ d/2, because the construction treats x again at every later stage. A_0 is bounded. A_0 is not closed, but its closure has the same property.

### Section 4: proof of (b)

19. **Reduction to the CPCP, OK.** If X fails the CPCP, then it fails the PCP, and (a) with (F4) gives the claim.
20. **The set C, OK, but the text only says "let C".** Reason: X has a bounded set that is not dentable. A slice of its closed convex hull always meets the set, so the closed convex hull has no slices of small diameter.
    (Rosenthal 1988, remark after Corollary 1.10.) "C has no slice of diameter < e_0" is correct.
21. **(4.1), OK.** (F2) in C~. The slice S = C itself is allowed. = Rosenthal, Corollary 1.7.
22. **(4.2), OK.** C~ = co(G(S) ∪ Q) by Krein-Milman, and l < b/a = t/2, ||q-g|| ≤ 2. = Bourgain, Lemma 13 = Rosenthal, Lemma 1.8.
23. **(4.3), OK.** Radii k, 2k, 3k, 6k; diam K^i ≤ 12k = e_0/5 < e_0. C\T is closed, convex and different from C, the minimal j is ≥ 1, and (F3) applies. It replaces Bourgain's Lemma 14, which cites Huff-Morris.
24. **(4.4), OK.**
25. **(4.5), OK.** Σ m_i S_i~ ⊂ T~ ∩ U~ for small slices, by the w*-continuity of the convex combination. The mass outside S~ is < 1/2, since each e_i outside S~ has e_i(x*) ≤ M-a. Dividing by m > 1/2 at most
    doubles the diameter. The CPCP is used only here, for the convex set T.
    The statement is stronger than Bourgain's Lemma 8: it treats the whole slices S_i and not only the sets V(S_i). In this form it is Rosenthal, Proposition 3.1, (1)⇒(2).
26. **(4.6), OK.**
    - Step 1: E(S_k) is not contained in a finite-dimensional space, so the e_k exist; E^⊥⊥ = E because dim E < ∞. The bound M = 1+4nM' holds. (Bourgain, Lemma 16.)
    - Step 2: the bound ||u+Σa_k w_k|| ≤ s passes from E(S'_k) to G(S'_k) one variable at a time, because the norm of X** is convex and w*-lower semicontinuous. The statement survives smaller slices,
      because G(L') ⊂ G(L) for L' < L. (Bourgain, Lemma 15.)
    - Step 3: the errors are 3h and 7h; 7hM = 7e/20 ≤ e/2; (1-e/2)^{-1} ≤ 1+e for e ≤ 1. (Bourgain, Lemma 17.)
    - The estimate holds for **all** points of the slices T_k, and not only for the points of c(V(T_k)) as in Bourgain. The reason is (4.2). In this form it is Rosenthal, Theorem 2.4.
27. **The construction: does every property survive when the slices shrink? OK.** I checked each one. The small diameter of Σ l_{w,i}S_{w,i} and its distance to x_w: yes, x_w is fixed. The distance > k from x_w: yes.
    The norming property of G': yes, it is a statement about all points of the slices. (i) and (ii): yes, for the same reason. The slices S_w, w in O_p, are final before the points x_w are chosen in the next step.
28. **The index i(p), OK.** D_p depends only on x_w, w in O_{p-1} ∪ O_p, and on vectors y_w in F_{p-1}. All of them are known after item 1 of the step from p to p+1, before Z_{p+1} is formed in item 5.
29. **Hypotheses (1), (2) of Lemma 4 for spaces D that become known later, OK.**
    (1): S_p ⊂ E_p + span{x_w : w in O_p}, and (i) holds for t_w = x_w. D_{p+1} and Y_{p+1} are killed by G_p.
    (2): D_{p+1} ⊂ E'_{p+1} + span{x_{w,i}}, and x_{w,i} lies in a slice that is contained in the slice of item 4, so G' norms D_{p+1} whatever x_{w,i} is.
    (4): dim D_{p+1} ≤ |O_{p+1}| = N.
30. **The martingale, OK.** ||z_w-x_w|| ≤ k/40. The increments of (z_w) are ≥ k-e_p, and the barycentre error is ≤ e_p+e_{p+1}. So ||ξ_p-η_p|| ≤ k/20 and ||ξ_{p+1}-ξ_p|| ≥ k-k/40-k/10 > k/2
    everywhere. (ξ_p) is bounded, has values in X_0 and converges nowhere.

### Text outside the proof

31. **Lines 16-18, misleading.** See Section 4.
32. **Line 170, incomplete.** For the PCP the open case is: finite cotype, contains ℓ_1, **not a Banach lattice, and without property (*-K) of Girardi-Johnson for every K**.

## 4. Main remark: a simpler order of the choices

Notation of the claim. In the step from p to p+1 the space D_p (p ≥ 2) is known after item 1 (this is item 3 of the text). E_{p+1} is fixed only in item 6. Girardi and Johnson remark (p. 211-212) that in a space without
finite cotype, for every finite-dimensional W and every finite-codimensional Z there is a finite-dimensional Y ⊂ Z such that W+Y has a basis with constant less than 10. So one can do the following.

- Y_2 = {0}. For p ≥ 2 replace item 5 by: choose Y_{p+1} in the common kernel of G_p and G' such that **D_p + Y_{p+1}** has a basis with constant < 10. The rest of the step, and (1) and (2), do not change.
- Put H_q = D_q + Y_{q+1} for q ≥ 2. Then S_1+H_2+…+H_q = S_q + Y_{q+1}. The projection onto it that kills the later H_j is P_q + T(P_{q+1}-P_q), where T is now the projection of
  D_{q+1}+Y_{q+1} onto Y_{q+1}. Its norm is at most 2+3·4 = 14. So the union of the bases is a basis of X_0 with constant ≤ 14+10·28 = 294.

Lemma 2, the lists, the index i(q) and the substitutes J_{q+1}(W_i^q) are not needed then. In terms of Bourgain's paper: in part (b) of the proof of Lemma 20, use Lemma 17 once more and add Y_{p+1} to E_{p+1}.
I checked the bookkeeping by hand and with exact matrices (part B of the script).

This does not make the claim wrong. It changes how it should be described: the obstacle that Girardi and Johnson met ("the above technique … seems not to work", p. 214) disappears, for spaces without finite cotype,
if the enlargement is delayed by one step. The remark does not cover Banach lattices: there Girardi and Johnson get only a superspace of D_p with a good basis, and not one of the form D_p+Y with Y in a prescribed
finite-codimensional subspace.

## 5. Attempts to break it

1. **X = c_0, X = C[0,1].** Both fail the PCP and have a basis. The theorem is trivial for them, and the proof runs.
2. **L_1 and its sums.** L_1 has cotype 2, so Theorem A says nothing about it. L_1 ⊕ (Σ ℓ_∞^n)_2 is covered by (a), and the conclusion is true because L_1 has a basis.
3. **CPCP without RNP.** For X = E ⊕ (Σ ℓ_∞^n)_2 from Section 2 one can also argue directly: take Bourgain's decomposition (F_n) in E and add complements of the F_n from the second summand. This confirms (b) here.
4. **Finite cotype by accident?** No. The proof stops exactly at item 5 of the step (line 151), that is at (F1), or hypothesis (3) of Lemma 4. The space B of Lemma 1 has a complement
   C = ker π that contains ℓ_∞^{n-1} isometrically (part D of the script). So if N is not bounded, hypothesis (3) with these lists puts ℓ_∞^{n-1} uniformly into X. Everything else in the proof is independent of cotype. With Y_p = {0}
   the proof gives back Bourgain's theorem on finite-dimensional decompositions, and nothing more.
5. **Hidden use of a known D.** I looked for a place in Section 4 where D_{p+1} is used before it is known. There is none. The norming sets are chosen for all points of the slices, and only dim D_{p+1} ≤ N enters in item 5.
6. **Non-separable X.** Nothing changes.

## 6. Computations rerun

The claim contains no scripts and no numerics. My own checks (one core, about one second):

- `audit/check_bookkeeping.py`, part A: Lemma 4 with random lists, 2 ≤ q ≤ 6, exact integer matrices. Direct sum, the formula for R_q, and R_q = 0 on all later H_j: correct in 1000 cases.
- Part B: the same for the simpler order of Section 4: correct in 1000 cases.
- Part C: Lemma 1 for random polyhedral norms in Auerbach position, exact rational arithmetic. The largest norm of a partial sum was 1 for n = 2 and 4/3 for n = 3 (bound: 2).
- Part D: the vectors in ker π that span ℓ_∞^{n-1}, n = 2,…,8.

These checks only support the reading by hand. The verdict rests on Section 3.

## 7. Literature check

**Girardi-Johnson, Canad. Math. Bull. 38 (1995), 207-214** (published version, read in full).
- p. 207: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has the RNP (respectively, CCP)."
- p. 211: definition of the (*-K)-property. p. 211-212: spaces without finite cotype have it, and so do Banach lattices.
- Proposition 5 (p. 213): if X fails the PCP and has (*-K), then X has a subspace with a basis which fails the PCP. This contains (a) and is stronger. It is not in the arXiv version math/9302204.
- p. 213-214: the RNP conclusion is stated only for spaces that also fail the CPCP. For spaces with the CPCP they write: "His argument is rather delicate; the above technique for passing from a finite dimensional
  decomposition to a basis seems not to work."
- So **(b) is not contained in this paper**, and the claim quotes it correctly.

**Other sources that I read, in full or at the cited places.**
- Bourgain, Studia Math. 67 (1980), 135-148: full text and page images.
- Rosenthal, Adv. Math. 70 (1988), 1-58 (text extract): (4.1), (4.2), (4.5), (4.6) are there as quoted in Section 3. Nothing on bases or cotype.
- López-Mena, Rocky Mountain J. Math. 27 (1997), 1177-1185 (text extract; the file `refs/lopezmena1997.pdf` of the constructor is a web page and not the paper). P. 1178: "it is unknown if RNP (PCP) is
  determined by subspaces with a Schauder basis". P. 1183 quotes Ghoussoub-Maurey, Theorem IV.6: the PCP is determined by the subspaces with a basis if X does not contain ℓ_1.
- López-Pérez and Soler-Arias, Studia Math. 219 (2013), 225-236 (arXiv:1309.3862): "It is a well known open problem [1] if PCP (resp. RNP) is determined by subspaces with a Schauder basis."
  The same authors, Extracta Math. 26 (2011), 317-325, Remark 2: open for the PCP.
- Bossard-López, "The point of continuity property: descriptive complexity and ordinal index" (hdl 10525/558): a second quotation of the Ghoussoub-Maurey theorem. Bossard, Fund. Math. 172 (2002), 117-152: complexity of classes of spaces only.
- Rosenthal-Wessel, Pacific J. Math. 136 (1989), 159-182; Argyros-Deliyanni, Pacific J. Math. 155 (1992), 29-70; Ghoussoub-Maurey-Schachermayer, Trans. AMS 317 (1990), 541-584; Schachermayer, Trans. AMS 303 (1987), 673-687:
  introductions read, texts searched for "basis" and "cotype". No result that contains (b).

**Seen only in part (abstract, review or first pages).**
- Hare, J. Math. Anal. Appl. 147 (1990), 599-603: a space failing the CPCP has a subspace with an FDD which fails the CPCP. No bases.
- López, J. Math. Anal. Appl. 239 (1999), 264-271 (Asplund spaces, CPCP): "The long-standing question of whether the RNP (resp. PCP, CPCP) is determined on subspaces with bases is still open."
- López-Pérez and Soler Arias, J. Math. Anal. Appl. 378 (2011), 734-740: the CPCP is determined by subspaces with a basis if X does not contain ℓ_1. The same authors, Israel J. Math. 191 (2012), 347-361: the PCP for such spaces.
  Soler Arias, thesis, Granada 2012 (hdl 10481/21726).

**Not opened; known to me only from quotations.** Wessel (seminar notes, Paris 1985-86; quoted by Girardi-Johnson, p. 207), Ghoussoub-Maurey, J. Funct. Anal. 78 (1988), Bourgain's course of 1979 (Publ. Univ. Pierre et Marie Curie 36),
Bourgain-Rosenthal 1980, Rosenthal, J. Funct. Anal. 76 (1988), Schachermayer, Lecture Notes in Math. 1267 (1987).

**Searches.** Works that cite Girardi-Johnson (2) and Bourgain 1980 (39 to 48, depending on the database), by title; zbMATH; web searches with several formulations; arXiv and Hexagon lists of November and December 2026.
I found no earlier proof of (b). The word "new" rests on this search. Two AI-written, unrefereed texts on neighbouring questions turned up; I read only their abstracts. hexagon:2612.02385 proposes a non-Hilbertian space all of whose
infinite-dimensional subspaces with a basis are Hilbertian. hexagon:2612.04508 proposes renormings of the spaces that fail the RNP. Neither abstract mentions subspaces with a basis that fail the RNP.

## 8. Required fixes, label, public sentence

**Fixes** (line numbers of the audited version; in brackets those of version `a67894e6`)

1. Lines 16-18 [20-22]: delete "cannot be chosen when D is known". Say that the auxiliary space can be chosen one step later, and mention the simpler order of Section 4, or adopt it.
2. Credits: (a) is a special case of Girardi-Johnson, Proposition 5, which also covers Banach lattices. Quote their remark on p. 211-212. For (4.5) and (4.6) quote Rosenthal 1988, Proposition 3.1 and Theorem 2.4:
   Bourgain's Lemmas 8 and 17 treat the sets V(S_i) and c(V(T_k)), and not whole slices.
3. Line 170 [312]: add the Banach lattices to the PCP case. Say that Wessel's theorem and Ghoussoub-Maurey, Theorem IV.6, are used as quoted by Girardi-Johnson and by López-Mena.
4. Lemma 4, line 72 [80]: replace 5 by 6, and state the normalisation of J_q and of the isomorphism W_{i(q)} → D_q.
5. Line 98 [106]: one line on the existence of C (step 20).
6. Keep "real" in every public statement, or add a remark on complex scalars.
7. (4.5), line 122: remove "(sic: any b <= a/2)" [already done].
8. Notation: S_p (subspaces), S_w (slices), S_X (spheres), and E, E_p, E(S), are too close to each other. Rename in the version for readers.

**One sentence for the sheet:**

> For real Banach spaces without finite cotype the answer is yes: if such a space fails the Radon-Nikodym property, then it has a subspace with a Schauder basis that fails the Radon-Nikodym property; for spaces of finite cotype the problem is open.

**Public text that I accept:**

> If a real Banach space contains the spaces ℓ_∞^n uniformly (equivalently, has no finite cotype) and fails the Radon-Nikodym property, then it has a subspace with a Schauder basis that fails the Radon-Nikodym property.
> So a counterexample to Bourgain's Problem 1 must have finite cotype, and for spaces of finite cotype the problem is open. (For the point of continuity property the same statement is due to Girardi and Johnson, 1995.
> We found no earlier proof for the Radon-Nikodym property.)

**Sentences that I do not accept:** "P003 is solved for a large class of spaces" without naming the class; any claim of novelty for (a); "the known technique fails for these spaces"; the same statement for complex spaces without a remark.

**The sheet as changed at 11:06 UTC today.** I read the new section "Our progress", the changed end of "What remains" and the line in `project_status.yaml`. They stay within the text above, and the credits are right. One small correction:
"What stays open. All spaces of finite cotype" is slightly too strong, because by Wessel's theorem (as quoted by Girardi-Johnson) the spaces that fail the CCP are settled. Better: "Spaces of finite cotype, with the restrictions listed under 'What remains'."

## 9. Later versions: Theorem B (outside this verdict)

Versions `dd82c49f` and `a67894e6` add Theorem B: *if X fails the CPCP, then X has a subspace with a Schauder basis (constant ≤ 90) which fails the PCP, and hence the RNP.* With Theorem A(b) this would show that a counterexample to P003 has
the CPCP and finite cotype. That is much more than Theorem A.

I read this proof line by line three times and found no gap; my notes are in `audit/THEOREM_B_first_check.md`. **This is not an audit of Theorem B.** I did not search the literature for it separately, and it needs its own audit
before anything about it is made public. If it is correct, it also contains Wessel's theorem as quoted by Girardi-Johnson, because the CPCP implies the CCP (p. 212 there).

## 10. Verdict

**VALID WITH MINOR FIXES** (list in Section 8). Theorem A is correct as stated, for real scalars. (a) is known. (b) seems to be new, it answers P003 for the spaces without finite cotype only, and it has a shorter proof than the one given.
