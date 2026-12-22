# AUDIT-PCP: hostile audit of PCP-PARTIAL.md

22 December 2026, 15:14-15:45 UTC. Auditor: the AI worker who wrote `AUDIT-B.md` and `AUDIT-C2.md`. One core, no git.

**Audited file:** `PCP-PARTIAL.md`, sha256 `f603d6e40432319d4962443010919016eb7bb7d8f4b6f0ec20e08237c2cf7be5`, 97 lines. Frozen copy: `audit-PCP/PCP-PARTIAL.frozen-f603d6e4.md`. The file was not changed during the audit.

## 0. Result

1. **Correct: VALID.** I found no gap in Theorem P, Corollary (a)-(c) and Lemma P1. The constants do not depend on D or n. Section 3 lists small corrections; none of them changes the proof.
2. **Theorem P is a case of a known theorem.** Its hypothesis implies the property (*-K) of Girardi and Johnson, and their Proposition 5 (1995) then gives the conclusion. The rest is a variant of a construction of Pełczyński (1971). I did not find in the literature that these spaces have (*-K), and I did not find (a).
3. **Corollary (c) needs no new theorem.** For closed subspaces of L_1(μ) the RNP and the PCP are equivalent (Bourgain and Rosenthal 1980). So Theorem 1 of the paper already gives (c). The same argument works for all closed subspaces of Banach lattices that do not contain c_0.
4. **Advice:** no section in the paper. One sentence for the paper and the sheet on subspaces of L_1 and of lattices (S1 in Section 7). Theorem P only on the sheet, as a short remark with the label "audit only" (S2).
5. `PCP-NOTES.md` contains since 15:20 a stronger and simpler statement (P2, Section 6). I wrote out a complete proof and found no obstacle, but nobody has checked my text. If another worker confirms it, S3 should replace S2.

## 1. The check, place by place

**Lemma P1, step (1).** ‖P‖ ≤ 1 and (Jx)_I = 2^{-j}x are right. 𝒩(Jx)^p = Σ_j 2^{j(α+1-p)}‖x‖^p with α+1-p ≤ -(p-1)/2, so c_p = (1-2^{-(p-1)/2})^{-1/p}. ℋ(Jx) ≤ 1.85 D^{1/2}‖x‖. So ‖J‖ ≤ c_p+2, and the two constants c_p+4 and c_p+2 are right. E embeds isometrically in ℓ_p^M(F) ⊕_1 ℓ_2^M with M = D(2^{n+1}-1).

**Step (2).** The intervals L_{j'} and I_n have different pairs (level, interval), so Σ u^p ≤ 𝒩(a)^p. The geometric series gives c'_p = 1+(1-2^{-α/p})^{-1}. For ℋ it gives 1+6.29 = 7.29 ≤ 8. Neither D nor n enters.

**Step (3).** The terms j = n give ‖v‖ ≤ D^{1/2}2^{-n/4}ℋ(a). With c''_p = (1-2^{-α})^{-1/p} and α/p ≤ 1/8 the bound for 𝒩(δ_k v) is right, and ℋ(δ_k v) ≤ 1.85 ℋ(a). The choice of n uses D, but the resulting constant C_p = (c_p+4)(c_p+2)(max(c'_p,8)+3) does not.

**The case p = 1.** c'_p → ∞ for p → 1, but p is fixed, and for p = 1 the text uses another norm, Σ‖a_i‖, for which T_k is a contraction. C_1 = 5·3·11 = 165.

**Preparation 1.** Per block there are h·dim F linear equations and m > h·dim F unknowns. The map (z_B) ↦ (t_i^B z_B) is an isometric embedding because ‖t^B‖_p = 1. Real and complex scalars are fine. X is infinite-dimensional because it fails the PCP, so Dvoretzky's theorem applies to X_0.

**Preparation 2.** The set A exists by the definition of the PCP. If a relatively weakly open set contains y and has diameter > δ, it contains a point at distance > δ/2 from y. The weak* compactness of (B_{X*})^k gives a finite W.

**H_1, H_2 and E_{n+1}.** The order is right: first finitely many functionals that norm F up to the factor 2, then H_1 in their common kernel, then functionals that norm F+H_1, then H_2 in their common kernel. For z = f+h_1+h_2 this gives ‖f‖ ≤ 4‖z‖, ‖h_1‖ ≤ 6‖z‖, ‖h_2‖ ≤ 3‖z‖. So F+H_1+H_2 is 13-isomorphic to F ⊕_1 H_1 ⊕_1 H_2, and C' = 13·max(C,2)·C_p works.

**FDD constant.** Π(1+ε_n) ≤ exp(Σ 2^{-n-6}) ≤ exp(2^{-5}) < 1.04 ≤ 2. A partial sum of the basis of Y is a partial sum of the FDD plus a partial sum inside one block, and block projections have norm ≤ 4. So 2+4C' is right.

**"Y fails the PCP" and the closure.** f_1,…,f_m ∈ B_{Y*} are extended by Hahn-Banach and filled up with zeros to k functionals. Then |f_i(w')| < 1/k + ε_{n+1} < η and ‖x_{t_w}-x_t‖ ≥ δ/4. The errors ‖x_t-y_t‖ sum to at most δ'/64. The passage to the norm closure (and to the weak closure) is right: a weakly open set that meets the closure meets B.

**Corollary (a), "only if".** The hint in the text is enough. Let A ⊂ ℓ_p(X) be bounded, s = sup_A ‖a‖ and ‖a_0‖ > s-η with a_0 ∈ A. Choose m with ‖P_m a_0‖ > s-η. The set {a ∈ A : ‖P_m a‖ > s-η} is relatively weakly open, because a ↦ ‖P_m a‖ is weakly lower semicontinuous. On it ‖(I-P_m)a‖^p ≤ s^p-(s-η)^p, which is small. Then one uses the PCP of X^m, which follows by finding small sets one coordinate after the other (or from Rosenthal's theorem that the PCP is a three-space property, J. Funct. Anal. 76 (1988)).

**Corollary (a), "if", and (b).** Right, with C = 1 in (a) and with the isomorphism constant of ℓ_p(X) in X in (b).

**Corollary (c).** Reflexive spaces have the PCP. A nonreflexive closed subspace of L_1(μ) contains ℓ_1. James's theorem is not needed: any fixed isomorphism constant of ℓ_1 in X will do. A finite-dimensional F ⊂ L_1(μ) is (1+ε)-isomorphic to a subspace of ℓ_1^m (approximate a basis of F by simple functions). Real and complex scalars are fine.

**Remarks 1-4 of the text.** Right, with the changes in Section 3.

## 2. Numerical test of Lemma P1

`audit-PCP/check_lemma_P1.py` (own code): p = 1, 1.1, 1.5, 2, 3, 6; F = ℓ_1^D, ℓ_∞^D, ℓ_2^D and a mixed norm; random vectors and a local search. No inequality of steps (1)-(3) is violated. The largest ratio (left side)/(right side) is 1.0000. The full partial sums for p = 1, D = 2, n = 12 have norm at most 1.0000 in the test; the text needs ≤ 11.

## 3. Small corrections for the text

1. **Lines 5-6 (known cases).** Girardi and Johnson are missing. For the PCP the case "no finite cotype" is theirs, not Theorem A, and the case of Banach lattices also belongs in the list. Subspaces of L_1 belong there as well (Section 4.2).
2. **Lines 7-8.** Add that Theorem P is a case of [GJ95, Proposition 5].
3. **Line 77.** E_0 = span{x_root} is {0} if x_root = 0. Take x_root ≠ 0.
4. **Lines 82-83.** The constant can be stated: C' = 13·max(C,2)·C_p.
5. **Remark 2.** "It has the CPCP" uses Theorem B, which is proved for real scalars only. Add: it fails (*-K) for every K. "It is not a subspace of L_1" already follows from the CPCP.
6. **(c).** Add Bourgain-Rosenthal.

## 4. Novelty

### 4.1 Theorem P is a case of Girardi-Johnson, Proposition 5

M. Girardi, W. B. Johnson, *The complete continuity property and finite dimensional decompositions*, Canad. Math. Bull. 38 (1995), 207-214. I read pages 211-213 again, in the arXiv version. A space has the (K,n)-local basis property "if each of its n-dimensional subspaces has a finite dimensional superspace which has a basis with basis constant at most K". It has the (*-K)-property "provided that each of its finite codimensional subspaces contains a finite codimensional subspace which has, for each n, the (K,n)-local basis property". Then:

> Proposition 5. If a Banach space X fails the PCP and enjoys the (*-K)-property, then X has a subspace with a basis which fails the PCP.

Lemma P1, Preparation 1 and the choice of H_1 and H_2 show exactly this: every finite-dimensional F ⊂ X_0 lies in a finite-dimensional subspace of X_0 with basis constant ≤ C'. So X has (*-K) with K = C', and the finite-codimensional subspace is X_0 itself. The tree construction in `PCP-PARTIAL.md` is the proof of Proposition 5. Girardi and Johnson describe it briefly, as a change in Rosenthal's proof of Bourgain's theorem on decompositions; `PCP-PARTIAL.md` gives all details.

*Caution.* They also define a weaker property (**-K), in which the finite-codimensional subspace may depend on n. Their sentence "We do not know any example of a space which fails the (**-K)-property for all K" is about the weaker property. Proposition 5 uses (*-K). So do not write that they know no space without the property that is used here.

### 4.2 Corollary (c): known equivalences and Theorem 1 are enough

For closed subspaces of L_1 the RNP, the PCP, the CPCP and strong regularity are equivalent. What I read:

- Edgar and Wheeler, *Topological properties of Banach spaces*, Pacific J. Math. 115 (1984), 317-350, p. 347: "For subspaces of L^1, the properties (PC) and RNP are equivalent." (There is no reference at this sentence.)
- Martínez-Abejón, Odell and Popov, *Some open problems on the classical function space L_1*, Mat. Stud. 24 (2005), 173-191, p. 176: "As it was shown by J. Bourgain and H. P. Rosenthal in [13], for subspaces of L1 the RNP and PCP are equivalent". Their [13] is Bourgain and Rosenthal, *Geometrical implications of certain finite dimensional decompositions*, Bull. Soc. Math. Belg. 32 (1980), 57-82. I have not seen the original.
- Rosenthal, Adv. Math. 70 (1988), Introduction: if the PCP subsets of X have the RNP, then the strongly regular ("SCSP") subsets have the RNP, too; "It is known that L^1[0,1] is a Banach space with such a property". This covers the CPCP and strong regularity.
- For lattices: Argyros and Petrakis, LMS Lecture Note Ser. 158, p. 20, Remark 4: "Let X be any separable Banach lattice not containing c_0. In [G-M] it is proved that a closed convex bounded subset K of X has the RNP if and only if it has the point of continuity property." [G-M] is Ghoussoub and Maurey, Lecture Notes in Math. 1166, not seen.
- A direct proof for the CPCP (mine, not checked by others) is in `audit-B/note-subspaces-of-L1.md`, for L_1 and for lattices without c_0.

*Consequence.* Let X be a closed subspace of a Banach lattice L that does not contain c_0, for example L = L_1(μ), and let X fail the PCP. Then X fails the RNP. By Theorem 1 it has a subspace Y with a Schauder basis that fails the RNP. The closed sublattice generated by Y is separable and does not contain c_0. So the unit ball of Y fails the PCP by the quoted theorem, and Y fails the PCP. Complex spaces are regarded as real spaces here; L_1(μ;ℂ) is then the lattice L_1(μ) ⊕ L_1(μ). This contains (c) and covers more spaces.

*In the other direction*, the proof of (c) in `PCP-PARTIAL.md` and the theorem of Bourgain and Rosenthal give a short second proof of Theorem 1 for subspaces of L_1. This includes the Bourgain-Rosenthal space, to which none of the older theorems on bases seems to apply directly.

### 4.3 The lemma and Corollary (a)

- *Pełczyński*, Studia Math. 40 (1971), 239-243 (read, pp. 239-242): every finite-dimensional F is well complemented in a finite-dimensional space with a good basis. His larger space consists of sequences (y_i) with the norm max_k ‖Σ_{i≤k} y_i‖. So it is a subspace of ℓ_∞^M(F). Lemma P1 is the same construction with this maximum replaced by weighted ℓ_p-sums over dyadic blocks. Johnson, Rosenthal and Zippin (1971) have a similar result. Girardi and Johnson use these results for spaces that contain the ℓ_∞^n uniformly. I did not find the version for p < ∞.
- *Szarek*, Acta Math. 159 (1987): the "local basis structure". Proposition 1.3: it holds if X contains the ℓ_∞^n uniformly. Proposition 1.5: it can fail for X ⊕ B for every B of cotype 2. So the part ℓ_p^M(F) in Lemma P1 cannot be replaced by a Hilbert space alone.
- *Pujara* (thesis 1971) studied the same local property under the name "finite dimensional subspace basis property". I saw parts of the thesis, but not his paper of 1975.
- *Lusky* (J. Funct. Anal. 138 (1996); Studia Math. 159 (2003)) proves the existence of bases from commuting approximating sequences and for three-space problems. This does not give Theorem P directly.
- I found neither "ℓ_p(X) has the local basis property for every X" nor (a). The searches also covered Ghoussoub-Maurey, Ghoussoub-Maurey-Schachermayer, Rosenthal (three papers of 1988 and 1989), Schachermayer, López-Pérez and co-authors, and the thesis of Soler Arias (2012), which lists the known cases for the PCP.
- *Not seen:* Bourgain's lecture notes of 1979, Bourgain-Rosenthal 1980 (Bull. Soc. Math. Belg.), Ghoussoub-Maurey 1985 and 1988, the Memoir of Ghoussoub, Godefroy, Maurey and Schachermayer, and Casazza's chapter in the Handbook. So "we did not find it" is the strongest statement that is justified.

## 5. A shorter proof of (a) (mine, not checked by others)

For p > 1 neither the Hilbert part of Lemma P1 nor the tree is needed.

**Lemma.** Let 1 < p < ∞, D = dim F, 2^r ≥ D, N = 2^n, α = (p-1)/2. Order the places (i,l), i ≤ N, l ≤ 2^r, lexicographically. Let E be the space of scalar arrays c = (c_{i,l}) with c_{i,l} = 0 for l > D. For a dyadic interval I of places put s_I(c) = Σ_{(i,l)∈I} c_{i,l}x_l ∈ F, and ‖c‖^p = Σ_{j≤n+r} 2^{jα} Σ_{I∈𝒟_j} ‖s_I(c)‖^p. If n is large, then F ⊕_1 G has a basis with constant ≤ (2+B_p)B_pA_p for a subspace G ⊂ E ⊂ ℓ_p^M(F), where A_p = 1+(1-2^{-α/p})^{-1} and B_p = ((1-2^{-(p-1)/2})^{-1}+1)^{1/p}. For p = 2 this is ≤ 63.

*Proof.* Step (2) of Lemma P1, applied to single places, bounds all partial sums of the unit vectors by A_p. Let Jx = (x_l^*(x)/N)_{i,l} and Pc = s_{all}(c), so ‖P‖ ≤ 1 and PJ = Id_F. For j ≤ n we have s_I(Jx) = 2^{-j}x. For j > n we have ‖s_I(Jx)‖ ≤ 2^{r-j}‖x‖, and these terms contribute at most 2^{rp}Σ_{j>n}2^{-j(p-1)/2}‖x‖^p, which is ≤ ‖x‖^p for large n. So ‖J‖ ≤ B_p. Put G = ker P. ∎

*Proof of (a), "if", for p > 1.* Let X fail the PCP. By Bourgain's theorem [Bo79, Proposition 5.4] a subspace Y ⊂ X with an FDD (E_n) fails the PCP. Take G_n for F = E_n. Then (E_n ⊕ G_n) is an FDD of Y ⊕_p (ΣG_n)_p ⊂ X ⊕_p ℓ_p(X) = ℓ_p(X), and its blocks have bases with uniformly bounded constants. So this space has a basis, and it contains Y. ∎

Numerical test of the Lemma: `audit-PCP/check_simple_lemma.py`, no contradiction.

## 6. The stronger statement P2 (not part of the audited file)

`PCP-NOTES.md`, Step 14 (15:15-15:20) proposes: *if X fails the PCP and, for some C, every finite-dimensional subspace of X is C-isomorphic to a subspace of every finite-codimensional subspace of X, then X has a subspace with a Schauder basis that fails the PCP.*

- I wrote out a complete proof with constants: `audit-PCP/P2-local-basis-property.md` (one page). It shows that such an X has (*-K) with K = 16(7C+9), and then uses [GJ95, Proposition 5]. The numerical test `audit-PCP/check_P2.py` gives no contradiction. After that I saw that the constructor had checked the same estimates in Step 15 of the notes, with matching constants.
- P2 contains Theorem P, (a)-(c), and the case of Girardi and Johnson that X contains the ℓ_∞^n uniformly. It is easier to state, and it says what a counterexample must look like: for every C it has a finite-dimensional subspace F that is not C-isomorphic to a subspace of some finite-codimensional subspace.
- **Status:** not audited. My text needs a second reader. The best choice is a worker who is neither the constructor nor I. I did not find P2 in the literature (one search).

## 7. Sentences

**S1 (accepted, for the paper and the sheet).** It is a consequence of Theorem 1 and of quoted theorems, so it has the label of Theorem 1.

> For closed subspaces of L_1(μ), and more generally of Banach lattices that do not contain c_0, the question has a positive answer for the PCP, too. In these spaces the RNP and the PCP are equivalent: for L_1(μ) by a theorem of Bourgain and Rosenthal (1980, quoted by Martínez-Abejón, Odell and Popov 2005, p. 176), and for lattices by a theorem of Ghoussoub and Maurey (1985, quoted by Argyros and Petrakis 1991, p. 20). So the subspace in Theorem 1 fails the PCP.

**S2 (accepted for the sheet, label "audit only").**

> *Audit only (AI-generated; it passed one hostile audit by another AI worker; no blind reconstruction; not checked by a human).* A real or complex Banach space X has the PCP if and only if every closed subspace of ℓ_2(X) with a Schauder basis has the PCP. More generally, let 1 ≤ p < ∞ and suppose that X contains, with one constant, isomorphic copies of all spaces ℓ_p^n(F), where n ∈ ℕ and F is a finite-dimensional subspace of X. If X fails the PCP, then X has a closed subspace with a Schauder basis that fails the PCP. The proof shows, by a variant of a construction of Pełczyński (1971), that such spaces satisfy the hypothesis of a theorem of Girardi and Johnson (1995, Proposition 5). We did not find the result in the literature.

**S3 (only after another worker has confirmed the text of Section 6; it then replaces S2).**

> *Audit only (…).* Let X be a real or complex Banach space, and suppose that there is a constant C such that every finite-dimensional subspace of X is C-isomorphic to a subspace of every finite-codimensional subspace of X. If X fails the PCP, then X has a closed subspace with a Schauder basis that fails the PCP. In particular, any Banach space X has the PCP if and only if every closed subspace of ℓ_2(X) with a Schauder basis has it. The proof shows that such spaces satisfy the hypothesis of a theorem of Girardi and Johnson (1995, Proposition 5). We did not find the result in the literature.

**Not to be used:**

- "The question for the PCP is answered." It stays open in general.
- "We prove that the RNP and the PCP are equivalent for subspaces of L_1." This is known.
- "A new method for the PCP." The method is that of Bourgain, Rosenthal, and Girardi and Johnson; only the local lemma may be new.
- S2 or S3 without the credit to Girardi and Johnson.

## 8. Advice

**Paper: no new section.** The theorem follows from Girardi-Johnson and a variant of Pełczyński's construction. Its status is weaker than that of Theorems 1 and 2. It does not settle the PCP question, and P2 may replace it today.

**Paper, Section 1.6, paragraph "The PCP": one change.** I propose this text in place of the part from "By the results quoted above" to the end of the paragraph:

```latex
By the results quoted above there is one if $X$ does not contain $\ell_1$ (see also Remark~\ref{rem:general}) or if $X$ contains the spaces $\ell_\infty^n$ uniformly. The last condition means that $X$ does not have finite cotype \cite[Th\'eor\`eme~1.1]{MP76}. There is also one if $X$ is isomorphic to a subspace of a Banach lattice that does not contain $c_0$, for example of $L_1(\mu)$. By a theorem of Ghoussoub and Maurey \cite{GM85} (quoted in \cite[p.~20]{AP91}) a separable subspace of such a lattice has the RNP if and only if it has the PCP, so the subspace in Theorem~\ref{thm:main} fails the PCP. For subspaces of $L_1(\mu)$ this equivalence is due to Bourgain and Rosenthal (quoted in \cite[p.~176]{MOP05}). So a counterexample, if there is one, has the CPCP and finite cotype, contains $\ell_1$, and is not isomorphic to a subspace of a Banach lattice that does not contain $c_0$.
```

New entry: `\bibitem[MOP05]{MOP05} A.~Mart\'inez-Abej\'on, E.~Odell and M.~M.~Popov, \emph{Some open problems on the classical function space $L_1$}, Mat. Stud. \textbf{24} (2005), no.~2, 173--191.` The theorem of Ghoussoub and Maurey is quoted for closed bounded convex subsets of a separable lattice; apply it to the unit ball of the subspace and to the separable closed sublattice that it generates. The case "X is isomorphic to a Banach lattice" is contained in the last sentence, because a space of finite cotype does not contain c_0. No proof in the paper changes.

**Sheet.** Put S1 into "What stays open". In "What remains" replace "and is not isomorphic to a Banach lattice" by "and is not isomorphic to a closed subspace of a Banach lattice that does not contain c_0; in particular, it is isomorphic neither to a Banach lattice nor to a subspace of L_1(μ)". S2 (or S3) can stand as one remark after that. If space is short, leave S2 out and keep S1.

## 9. Independence and files

- I also read `PCP-NOTES.md` (versions of 15:14, 15:20 and 15:35 UTC), and for the advice `SHEET-TEXT.md` and Section 1 of the paper in the versions of 15:23 UTC.
- I am the author of `audit-B/note-subspaces-of-L1.md`, of Section 5 and of the text in Section 6. These three are not audited by anybody.
- This is one audit. There is no blind reconstruction of Theorem P.

| File in `audit-PCP/` | Content |
|---|---|
| `PCP-PARTIAL.frozen-f603d6e4.md` | the audited text |
| `check_lemma_P1.py`, `.out` | test of Lemma P1 |
| `check_simple_lemma.py`, `.out` | test of the lemma in Section 5 |
| `P2-local-basis-property.md` | proof of P2 (Section 6), sha256 `2d32db309141144d2597991f90fb81bcd6811e136021668976c17a1183bdf9a3` |
| `check_P2.py`, `.out` | test of its Steps 3 and 4 |
