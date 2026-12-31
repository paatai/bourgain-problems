*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 with a list of 154 corrections of the author of `NOTE-NON-DEGENERACY-ODD-POWERS.md` (the whole text, with attempts to refute it, a second derivation of the main term, and the powers of all terms). The auditor tried to refute the argument at every place where a loss of a small fixed power would be fatal, and did not succeed. Version 2 alone would have got the verdict "gap" because of Remark 2.1a (i); others had found this gap before, and it is closed. Two more arguments were incomplete (3.2, 3.3) and are repaired. The verdict is for version 2 together with the 154 corrections of the author, and "corr. ..." means these corrections; the list is not published, but its corrections are made in the published version. The auditor also compared the final file of the author with them. The published version differs from that file only in sentences on the state of the text, in names of files, in the form of the formulas, and in the division into three parts. The sentences which are named in 3.8 are rewritten in it; the order of (3.11) and (3.12) is not changed. In Section 6 the main term is derived a second time and tested numerically; Section 7 also contains a numerical test of Section 6 of the note. All numerical results are evidence and not proof. The programs are in `checks/non-degeneracy-6`. sha256 of the original report: c35afdca8ed0c63cbfa4619152e056247e28d19b85dea0d59e70d43cd9a0c4fe.*

# Sixth audit of [N] = `NOTE-NON-DEGENERACY-ODD-POWERS.md` (condition (N\*), odd powers p >= 5)

Part of this audit: attempts to break the whole argument, a second derivation of the main term, power counting by a program. 31 December 2026.

## 0. Object, version, verdict

* **[N]** = version 2, 135795 bytes, sha256 `91aec7c3cca2b3aba980ef0b463a469179927d17dfe35ed26df5c7821e58a15a`.
* **Corrections of the author**: his list of corrections to version 2, 154 entries, 118858 bytes, sha256 `ac39721ca02c1990f040bbad3b9bb05ad9577296518758e035780dcdb0402b9c`. I applied all 154 replacements to v2 by a program: every old text occurs exactly once in v2, no two places overlap, and the result has 165289 bytes and the sha256 `b4acf4c0e66379a1bf462531a27e21ba79fedae87c5671ef43651343b7580aab`. It is identical with the author's working file. I call it **the corrected v2**. (I audited first an earlier state with 109 entries, sha256 `a3356ba19e0dcb420e1db9ad34352cc0ea8790c255d25143da346d891ebffc18`, and then all differences of the two corrected texts: 45 new entries and 25 changed ones.)
* **Final file of the author**: 168469 bytes, sha256 `fac398fc1944afcf48b7cbd5ed9ce92b837a12647ddb191d0a46512fc526e71f`. It differs from the corrected v2 only in the status paragraphs, in names of files and in some sentences of Section 11 (compared by a program). So the verdict on the mathematics holds for it, too. For its status paragraphs see 3.8.
* **[C]** = `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md`, sha256 `df7455f024108def8ff9d642d3507bcb857e73b8b0e436d46b70f9f10182a94c`. Its (1.4)-(1.16), Lemma 2 and Lemma 9 (a) are taken for granted.

**VERDICT FOR THE PART AS A WHOLE: VALID WITH MINOR FIXES**, for v2 (sha256 `91aec7c3...`) *together with the list of corrections named above* (sha256 `ac39721c...`). Nothing has to be added to the proofs: the one argument which I had missed in the state with 109 entries (3.7) is now contained in corrections 142 and 143.

*v2 alone, as printed, would get the verdict GAP*: Remark 2.1a (i) is false as printed, and it is used at one place in the proof of Lemma 6.2. This gap is closed completely by corrections 1 to 4; I derived the repair (3.1). At two more places the printed argument of v2 does not give the claimed power of M (3.2, 3.3); corrections 91, 94 and 84 repair them completely; I derived these repairs, too. All other findings are local. So v2 must not be published without the corrections.

I tried to break the argument at every place where a loss of a fixed small power of M would be fatal, and I did not succeed. Theorem 2 rests on the quoted facts of [C]. Theorem 3 rests in addition on the whole of [C], which I only read.

*What I must say about my own work.* In my first two passes I had marked Remark 2.1a (i) as correct and had seen there only a harmless problem at the end points t = 0, T. The real error (the time derivative of P_yN(u) is not bounded by y^2) was found by others; I learned it from the list of corrections. The same is true for the points 3.2, 3.3, for the unstable row in 3.4 and for several smaller corrections (list in Section 10). So my sentence "I found no other gap" has only the weight of one careful reader who had overlooked these points at first.

## 1. Verdicts

"derived": I derived statement and proof myself. "checked": I followed the printed proof line by line and recomputed all exponents. "read": read only. All verdicts are for v2 with the corrections; where v2 alone would get another verdict, this is said.

| Item | Verdict | Basis, remarks |
|---|---|---|
| Lemma 1.1 | VALID WITH MINOR FIXES | (a), (b) derived; (c) checked, not used in the end (corr. 6, 108, 112) |
| Lemma 1.2 | VALID WITH MINOR FIXES | (T1)-(T3) derived; (T4) checked, not used in the end (corr. 2, 3, 7, 108, 113, 114) |
| (1.1) | VALID WITH MINOR FIXES | derived (corr. 8, 61) |
| Lemma 1.3 | VALID WITH MINOR FIXES | derived (corr. 9, 10) |
| (2.1)-(2.4), Lemma 2.1 | VALID WITH MINOR FIXES | derived (corr. 11-14, 62, 76, 77, 115-117) |
| Remark 2.1a (i) | **GAP** in v2, repair complete | false as printed in v2; corrected statement derived (corr. 1-4) |
| Remark 2.1a (ii) | VALID | derived |
| Lemma 2.2 | VALID WITH MINOR FIXES | derived, all cases (corr. 15, 63) |
| Lemma 2.3 | VALID | derived; weights also checked by a program |
| Lemma 2.4 (h1)-(h3) | VALID WITH MINOR FIXES | derived (corr. 78: lower bound for R in (h3)) |
| Lemma 2.5 | VALID WITH MINOR FIXES | derived for frequencies <= 4L; as printed in v2 it is false for one single mode with lambda >> L; not used there (corr. 118) |
| Lemma 2.6 | VALID WITH MINOR FIXES | derived (corr. 16, 17, 79, 119-121) |
| Section 3.1, (3.1)-(3.4) | VALID WITH MINOR FIXES | derived from the negation of (N*) (corr. 18-20, 122) |
| Lemma 3.1 | VALID WITH MINOR FIXES | derived (corr. 21, 22, 80) |
| Lemma 3.2 | VALID | derived (corr. 23, 24 are details) |
| Lemma 3.3 | VALID WITH MINOR FIXES | derived (corr. 25-27, 81) |
| Lemma 3.4 | VALID WITH MINOR FIXES | derived in full detail, also tested numerically (corr. 28, 123, 124) |
| Section 3.5: choice of Lambda_6 and Q, (3.7)-(3.10), (3.12) | VALID WITH MINOR FIXES | derived (corr. 29-34, 64, 82, 125, 126) |
| Lemma 3.5 | VALID WITH MINOR FIXES | derived; also by the symmetry tests of Section 5 (corr. 35, 126, 127: one line for the upper bound) |
| Lemma 4.1 | VALID | derived (corr. 38, 65, 128, 129: details) |
| (4.2)-(4.6), Theorem 2 from Prop. 4.2 | VALID WITH MINOR FIXES | derived (corr. 36, 37, 39: a truth is a pair, no choice) |
| Lemma 5.1 | VALID | derived; the loss is M^{2c_3(p-1)} <= M^{1/50} against M^{-1/2} |
| 5.2, 5.3 | VALID | derived |
| Lemma 5.2, (5.4), (5.5) | VALID | derived, all signs (corr. 66: wording) |
| (6.3), edge | VALID WITH MINOR FIXES | derived (corr. 40, 41, 67) |
| Lemma 6.2 | VALID WITH MINOR FIXES | derived (corr. 4, 42-44, 130-132); v2 alone: gap through Remark 2.1a (i) |
| (6.5)-(6.7) | VALID WITH MINOR FIXES | derived (corr. 45, 68) |
| Proposition 6.1 | VALID WITH MINOR FIXES | derived item by item, power count by a program (corr. 69, 83, 84, 101, 102, 133) |
| Lemma 7.2 | VALID WITH MINOR FIXES | derived; closure of the table also by a program (corr. 47-54, 85-93, 134-140) |
| Lemma 7.3 | VALID WITH MINOR FIXES | derived (corr. 94-96, 141-143; see 3.7) |
| (7.3), (7.5), (7.6), (7.8) | VALID WITH MINOR FIXES | derived, main term twice, Section 6 (corr. 55, 57, 97-99, 144, 145, 148, 149) |
| (7.7) | VALID WITH MINOR FIXES | derived (corr. 56, 146, 147) |
| Proposition 7.1 | VALID WITH MINOR FIXES | derived (corr. 47, 87, 98, 100) |
| Proposition 8.1 | VALID | derived twice (corr. 58-60, 103, 150, 151: details) |
| Lemma 9.1 | VALID | derived twice |
| Proposition 4.2 | VALID | derived from the above (corr. 104, 152: details) |
| Theorem 2 | VALID WITH MINOR FIXES | because of the items above |
| Theorem 3 | VALID WITH MINOR FIXES | *conditional on Theorem 1 of [C]*. I checked that the list of Section 10 is complete and each change correct (corr. 70-73, 75, 105, 109, 153, 154); the proofs of [C] I only read |
| Section 11, status sentences | VALID WITH MINOR FIXES | corr. 74; see 3.8 and Section 9 |

The six items of this audit:

| Item | Verdict | Where |
|---|---|---|
| (a) logical structure | VALID | Section 4; no circular choice, nothing missing between Prop. 6.1, 7.1, 8.1, Lemma 9.1 and Theorem 2 |
| (b) test cases p = 3, random potential, Z = iu, u_x, u_t | VALID | Section 5; the coefficient vanishes exactly where it must |
| (c) main term (7.1), (3.11) | VALID | Section 6; derived a second time, all signs |
| (d) powers of M | VALID WITH MINOR FIXES | Section 7; for v2 with the corrections (3.2-3.4) |
| (e) information outside of the cells | VALID | Section 8; none is used |
| (f) Section 11, Theorem 3 | VALID WITH MINOR FIXES | Sections 3.8 and 9 |

## 2. What is derived, checked, only read

Derived: everything marked so above; the main term in two independent ways. Only read: the proofs of [C] (Sections 1 to 6), `RESULT.md` and `RESULT-LARGER-P.md`, the list of corrections of the author to [C] (not part of this audit; 25 entries, 19959 bytes, sha256 `baf9b1249f50b470469f1bf83890e5f2018060f5ad09eee392920180b6cf537c`). Papers: Bringmann-Staffilani (arXiv:2505.22478v2), Theorem 1.1 and Section 1 read; Cacciafesta-de Suzzoni (arXiv:1512.02069), Theorem 1, Assumption 1 and Remarks 1.1-1.3 read; Barashkov-Laarne (arXiv:2211.16111), abstract only. All numerical results below are evidence and not proof.

## 3. Findings

### 3.1. Remark 2.1a (i): wrong in v2, used in Lemma 6.2 (b). Serious; repair complete
v2 says that d_t^n R is (M^{-2c''} Omega)^n times functions of G^*, so that the part of rho with time frequencies >= c Omega is <= M^{-B}. This is false: d_t of a factor u_y contains P_yN(u), whose time derivative is not bounded by y^2 (N(u) contains products of high waves), and at t = 0, T the extension by free waves has a kink. So only one derivative of the nonlinear part is available.

*Repair (corr. 1-4), my derivation.* Let R_0 = R, d_t R_{l-1} = R_l + r_l, R_l the free part (each time a factor <= C M^{-2c''} Omega), r_l the products with exactly one factor -i 1_{[0,T]} P_yN(u). Then the part with time frequencies >= c Omega is at most C_n sum_{l<=n} Omega^{-l}(M^{-2c''}Omega)^{l-1} b + C_n M^{-2nc''} b <= C Omega^{-1} b for n = n(c''), where b = C j_0^{1/2} l is the bound of (T2). It is important that this part keeps the factor b. This needs (T2) for R_l and r_l also outside [0,T], i.e. for S(s) applied to all factors with the same s; true, because S(s) is unitary and commutes with the covariance (corr. 2, 3).

*Where it matters.* Only in Lemma 6.2 (b), "H big, one wave of the same type", 1/Lambda_6 <= j_0 <= 1: Omega = c j_0 Lambda_6, b = j_0^{1/2}: Omega^{-1/2} b Lambda_6^{-1} = Lambda_6^{-3/2}. With the bound Omega^{-1} from (1.1) alone one would get only Lambda_6^{-4/3} at the worst j_0 = Lambda_6^{-2/3}. For j_0 >= 1 the product of the amplitudes is as good as (T2), and Lemma 2.1 itself is enough. (Corr. 107 is right: Prop. 6.1 would survive the weaker bound, because at those places another factor kappa^{-1/2} is available.)

### 3.2. Sections 7.2, 7.3: the parts which come from Phi are not localised near x_Q. Medium; repair complete (corr. 91, 94)
e~_Phi, G^*r_Phi and the source of d are bounded near x_Q only; far away one has only the weight. v2 uses the resolvents (1+GA)^{-1}, (1+G^*A)^{-1} for them as if they were localised. In the norm of the whole region |x-x_Q| <= Lambda_6 M^{Cc''} the source is larger by up to (Lambda_6/M)^{1/2}. For d in 7.3 this would be fatal: the small transitions with d would give M^{-3/2+c_1} instead of Lambda_6^{-1} = M^{-2+2c_1}, and H = M^{-3/2-c}. (For e~_Phi and G^*r_Phi it would be harmless.)

*Repair, my derivation.* Use the norm sum_lambda sup_{R >= R_lambda} (M/R)^{1/2} ||chi_R P_lambda F_hi||\_X + n_1 sup_{R >= R_M} (M/R)^{1/2} ||chi_R F_L||\_{L^inf L^2}, R <= Lambda_6 M^{4c''}. One vertex lambda -> lambda' at the radius R: for R >= R_lambda nothing is lost. For R_{lambda'} <= R < R_lambda one loses (R_lambda/R)^{1/2} <= (lambda/M)^{1/2}; for lambda' << lambda there remains (M lambda')^{-1/2}, for lambda' ~ lambda only a constant is lost. lambda -> L costs n_1^{-2} lambda^{-1/2} (lambda/M)^{1/2}. So one step has the norm <= C n_1^{-1/4} M^{Cc''}, the radius grows in all n_B steps by less than Lambda_6 M^{2c''}, and the remainder of the Neumann series is controlled by the a priori bound M^C. The source of d satisfies ||chi_R sZ||\_{L^2} <= (R/M)^{1/2} Lambda_6^{-1} for all these R. Hence the bounds of v2 are true for all R <= Lambda_6 M^{3c''}.

### 3.3. 6.5 (E), M^{3c_1} <= j_0 <= M_-/10: a factor used twice. Minor to medium; repair complete (corr. 84)
v2 uses the factor M^{-1/2+c_5} of a wave which balances zeta_lambda and in addition the gain of (6.3). In the second alternative of (6.3) that wave can be one of the two waves of the alternative. Without this factor the term is Lambda_6^{-1}(j_0 Lambda_6)^{-1/2} <= Lambda_6^{-1} M^{-1-c_1/2} = M^{-3+3c_1/2}; needed is M^{-3+4c_1}. So there is still the room M^{5c_1/2}. In 6.4 and 6.5 (D) no factor is used twice (checked again after this finding).

### 3.4. Table 7.2, rows omega: neighbours of N. Medium; repaired (corr. 47-53)
In v2 the entry for omega in s_k is M^{-1/2+c_5}n_1^{-1} for all k. With it the table is not stable under the small transitions between s_k (k comparable with M_-) and N, which cost only M^{-1/4} for A and M^{-1/2} for B. The entries of v2 are true (I ran a closure program over all blocks), but the sentence "the table is stable" was not. In an earlier state of the list the new entry M^{-1/2+c_5}(k n_1)^{-1/2} was not proved for k > M/n_1, because the source B zeta_{U_7} -> s_k is only bounded by M^{-1}; the correct entry is **M^{-1/2+c_5}(k n_1)^{-1/2} + M^{-1+c_5}**, as it now stands in correction 50. It is not larger than the old entry, the table is stable, no later use changes.

### 3.5. Sections 3, 6, 7.1: local repairs which are necessary. Minor to medium; repaired
* (3.7), (d6) are false for w comparable with Lambda_6 (the window then contains the low modes of Z). Needed only for w <= Lambda_6/2; now stated for w <= (3/4)Lambda_6 (corr. 29, 32, 41). Found by me independently.
* (3.9): the factor k^{kappa_0} of (3.8) was missing; harmless for k <= M^3 (corr. 82).
* Lemma 6.2: bounds without the weight hold only for |x-x_Q| <= Lambda_6 M^{Cc''} (corr. 42, 44).
* 6.5 (D), (E): the slaved part of zeta jumps at the times t_j and is not in X; its high modulations need the separate bound of corr. 45. Correct: the sum of the squares of the jumps is <= C n_1^{-6}||OH||^2, the kernels are almost orthogonal for Omega >= n_1^7.
* 7.1 (A): op(A^lg) <= M^{-1} is not contained in (2.5): one single wave ~M gives only M^{-1/2}; true because the three-wave transition is non-resonant (corr. 47; found by me independently).
* (6.3), last sentence: needs that one of the two big factors is >= Lambda_6 (corr. 67; found by me independently).
* Lemma 3.1 for intervals of a length comparable with M (corr. 21, 22); s = 1/2-kappa_0 outside of the printed range of Lemma 2 of [C] (corr. 19); mean of V^flat (corr. 15): found by me independently.

### 3.6. Points which an earlier state of this report called open and which are now repaired in the author's list
* 7.6 item 1: a wave Z_x together with u_y, y >= 1000W, is not covered by (d3). Add ||Se_1 Z_x u_y||_{L^2} <= a^2 M^{-1/2+c}; with (h1) this is negligible. Now corr. 98.
* 7.5 item 8, 7.6 items 5, 6: "G contains a factor with a frequency >= ck" is not true for the small transitions between N and its neighbours f_k (k <= 16M_+) and s_k (k >= M_-/16). The product of the three norms of the table is enough: HS(omega_{N_7'}) sup|e~| op(xi_{f_k}) <= M^{-1+3c_5} M^{-1/2+c_5} M^{-1+c_5}, and in 7.6 <= M^{-1/2+c_5} a M^{-1/2+c_5} M^{-1+c_5}. Now in the new text of corr. 47.
* 7.1, "smaller by a factor M^{-1/2}" for a visit of f_mu: true only for mu >= 8^4 M_+; for smaller mu the region is not larger. Now corr. 87.
* (T4) and Lemma 1.1 (c) are proved and not used. Now said in corr. 108.
* Correction 74 (Section 11): I had doubted that weak solutions with Law(u(t)) = mu are known for all these powers. This is resolved: Theorem 1 of Cacciafesta and de Suzzoni (arXiv:1512.02069) gives a weak solution whose law is the Gibbs measure at every time, for a class of nonlinearities which includes all polynomial ones (Assumption 1), and their Remark 1.2 says that the result can be deduced from the paper of Bourgain. The new text of corr. 74 is correct.

### 3.7. 7.3, the factor sZ in the terms with s. Minor; repaired by corrections 142 and 143
*Found by me in the state with 109 entries, before these corrections existed; the author's list says that the fourth auditor found it, too.* The proof of Lemma 7.3 estimates <<zeta, R s Z xi>> by (h2) and needs ||sZ||\_{L^2} <= M^{1/2}Lambda_6^{-3/2} on |x-x_Q| <= R_M. The only bound of sZ which was printed there was ||s||\_{L^4}||Z||\_{L^4}. For the waves s_kappa with kappa > M_+ this is not enough: Lemma 6.2 gives on this small ball only ||s_kappa||\_{L^4} <= kappa^{1/2}Lambda_6^{-3/2}, which may be Lambda_6^{-1}, and (h2) would give M^{1/2}Lambda_6^{-1} = M^{-3/2+2c_1} > H. The bound of the lemma is true nevertheless.

*My proof.* Lemma 2.5 gives ||s||\_{(R_M)} <= M^{1/2}Lambda_6^{-3/2} for all frequencies of s, and |Z_k| <= 1 on this ball for k <= 16pM_+ by (3.8) and Bernstein's inequality. A factor Z_k with k >= 16pM_+ comes together with s_kappa, kappa >= ck, and then ||s_kappa||\_{L^4}||Z_k||\_{L^4} <= kappa^{1/2}Lambda_6^{-3/2}M^{-1/2} <= M^{-1/2}Lambda_6^{-1}, or with a wave of w of a frequency >= ck, and then one has k^{-1/2}(k/M)^{1/2}||s||\_{(R_M)} <= Lambda_6^{-3/2}. With the factor M^{1/2} of (h2) all this is <= M^{-2+3c_1+Cc''}, and M^{-7/4} is needed.

The text of corrections 142 and 143 proves the same bound in a slightly different way (with (2.2) on the ball of radius R_kappa for the case of a wave of w). I checked it: it is correct and complete, also for the source of d (all radii R <= Lambda_6M^{3c''}) and for the blocks d_lambda, lambda >> M. My text is not needed any more.

### 3.8. Small points which are still open. None of them touches a proof
* v2 and the corrected v2 still contain "no gap is known" (Section 0) and "No audit. ... no other person or agent has checked it" (Section 11). In v2 one argument was wrong (3.1) and two were incomplete (3.2, 3.3). In the author's final file these sentences are replaced.
* *Final file, paragraph "What no auditor has seen"*: it says that corrections 110 to 154, and the changes in the text of 25 earlier ones, were not seen by an auditor. This is no longer true: I checked all of them against my own derivations (Section 10). Write for example: "Corrections 110 to 154 and the changes in 25 earlier ones were made after the audits 1 to 5; the sixth auditor checked them." The row for this report should read: "version 2 alone: a gap, because of Remark 2.1a (i); with corrections 1 to 154: valid with minor fixes". (Done in the published version, in its first paragraph; the table of reports of the final file is not part of it.)
* *Final file, box in Section 0*: "most parts of the proof were checked line by line by one auditor only" is a cautious sentence. I went through the whole text and derived what is marked so in Section 1.
* *Final file, Section 11*: "It is new for p = 7, 9, ..." should be "As far as we know it is new for p = 7, 9, ...": a search of the literature is no proof of novelty. (Done in the published version.)
* (3.12) is printed before (3.11).
* v1 (sha256 `5055f58282386b2f419a6a095ec82bc03b865e27f73c07f38af649217aadfbc7`) had the open placeholder `@@STATE@@` in Section 0; v2 repairs it. This is the only error which I had found in v1 and which v2 itself repairs; no statement or estimate that is used differs between v1 and v2.

### 3.9. Last pass: do the types of error which were found occur at a place that nobody has named?
The real errors of v2 are of a few types. I went through the corrected v2 (state with 109 entries) once more only with this question.
* *A (T2)/(T3) bound is multiplied by a gain of Lemma 2.1* (type of 3.1): this happens only in Lemma 6.2 (b) and in 6.5 (D), and there Remark 2.1a applies. In Lemmas 2.2, 2.6, 3.3, 3.4 either the one or the other is used. In 7.2 (d) and (7.7) the factor j^{1/2} comes from Bernstein's inequality and not from (T2), so it is also there for the parts of high modulation.
* *Slaved parts (which jump at the times t_j) as factors in Lemma 2.1, (2.4) or (h3)*: only zeta_L in 6.5 (D), (E) (corr. 45) and Delta Z_L in (7.7) (the jump argument has to be applied to Delta Z_L itself and not to its product with other waves: corr. 147). At all other places only sup norms, L^2 norms and (h2) are used for them.
* *Functions which are not localised near x_Q* (type of 3.2): s (weighted norm in Lemma 6.2), e~_Phi, G^*r_Phi, the source of d (corr. 91, 94), and Z itself (weights of 3.5). No other.
* *A factor used twice* (type of 3.3): no further place in 6.2, 6.4, 6.5, 7.5, 7.6.
* *Neighbouring blocks, where (2.2) can not be used* (type of 3.4): 6.4 (1) (corr. 69), 7.1 (corr. 47), 7.3 (corr. 96), and (7.4), (7.7) for s_k with k near M_-; there L^4 times L^4 and the entries of the table give the printed bounds.
* *The norm of a wave of frequency kappa >> M on the small ball |x-x_Q| <= R_M*: the L^2 norm is controlled by Lemma 2.5, the L^4 norm only on the ball of radius R_kappa. This gave 3.7; the other places (6.4 (1), 7.2 rows f_k, 7.5 no. 8, 7.6 no. 6) use the L^2 norm or have the second factor.

## 4. (a) The logical structure in my own words

**What is to be shown.** (N*) says: if the backward linearised flow along u is started from 0 at time T and is allowed to jump in the observed modes (|n| <= N) at the times t_j, then the solution can not be of size one in the observed modes while all jumps, and its value at time 0 in the modes <= K, are smaller by a power of theta. If (N*) fails for u, then after removing the jumps there is one continuous solution Z of i Z_t + Z_xx - V_0 Z = A_u Z + (tiny) with ||PZ(t_0)|| = 1, Z(T) = 0, and Z(0) tiny in all modes. The modes above K are tiny at time 0 because the linearised flow gains smoothness: the modes >= k of Z have size k^{-1/2} at most.

**What is fixed.** First the discrete data q = (t_0, Q, Lambda_6); there are only theta^C possibilities. Then rho, that is the initial value without two small Gaussian packets which are localised in |x-x_Q| <= CM. rho contains everything else, in particular the wave v_2 with frequencies near -2M. Then a cell n: the values of the low modes (<= 2n_1 = 2M^b) of u and of Z at the times t_j = jT/J_1, J_1 ~ n_1^6, in |x-x_Q| <= Lambda = M^{2-c_1}, with the accuracy M^{-200}. A cell is described by about M^{2-c_1+8b} real numbers, so there are at most exp(M^{2-c_1+8b}) cells. In each cell one representative pair (u_n, Z_n) is chosen once for all, independently of the random packets.

**What is random.** The packet g^1 (about MW modes near 6M) and the packet g^3 (about MW modes near 3M, multiplied by the small number delta = M^{-1/2+c_3}). g^1 is used in two independent copies g_0^1, g_1^1 with the same g^3: by the Cauchy-Schwarz inequality the measure of the bad set of a cell, squared, is at most the measure of the triples for which both (g_0^1, g^3) and (g_1^1, g^3) are bad.

**Where the smallness comes from.** For nu = 0, 1 one builds a *model* for the wave zeta_psi that starts at time 0 near the frequency 7M: the model uses only the low modes of the observed solution at the grid times and is a (nearly) polynomial function of g^3. The number P_psi^(nu)(g^3) = -<<S z_*, A zeta_psi>> is what Green's formula gives for the trace of Z(0) at psi. For true pairs (u', Z') of the cell the trace of Z(0) is zero, so P_psi^(nu) equals the error between truth and model, and this error is at most M^{-3+4c_1} (Prop. 6.1): it comes only from the waves above Lambda_6 = M^{2-2c_1}. On the other hand the derivative of P^(1) - P^(0) with respect to g^3 is, up to small errors in the Hilbert-Schmidt norm, a fixed bilinear form B_0 which depends linearly on e_1 = G_1[g_1^1] - G_1[g_0^1] (Prop. 7.1). It describes the collision (6M, 3M, -2M) -> 7M, which is resonant since 36 + 9 + 4 = 49, and its coefficient is A = D_{z + (i/2) beta p}S(p). With overwhelming probability in (g_0^1, g_1^1) the form B_0 has about MW singular values of nearly the maximal size (Prop. 8.1: second moments, fourth Schatten moment, Gaussian concentration). A polynomial map with r ~ MW large singular values can be small only on a set of Gaussian measure (epsilon_0/(varsigma sqrt r))^r = M^{-(c_3-4c_1-c)r} (Lemma 9.1). This is exp(-M^{2-c-Cc''}), and it beats the number of cells because c < c_1 - 8b. The difference of the two copies is taken in order to remove the contributions which do not contain g^1: they are partly larger than B_0 (for example a small transition near 3M combined with one large transition) and nothing is known on their sum. In the difference only the part that is linear in e_1 remains at the leading order.

**Where "Z(0) = 0 and Z(T) = 0" is used.** (1) In Lemma 5.2 (a): the boundary terms of Green's formula vanish; so the trace can be computed from low modes alone. (2) In (5.4): since Z(T) = 0, the high modes of Z are determined (slaved) by the low modes at the grid times and by u; so they need not be put into the net. (3) In Lemma 3.3, Step 3: near each of the four frequencies Z is i alpha^T u with a slowly varying real phase alpha^T that vanishes at T; since Z also vanishes at 0, the total phase is zero, alpha^T = -alpha^0. This converts the coefficient into one with the phases counted from the time 0, and with (3.4) these are small near t_0. Without Z(0) = 0 the total phase would be unknown; for example Z = iu for t <= t_0 would be possible, and for it the coefficient vanishes (Section 5).

**Where "Z is not small at t_0" is used.** Only in Lemma 3.2 and Lemma 3.5: the function b = z + (i/2) beta p is at least 1/2 in the average near t_0, because beta p <= C/lambda_* is small. For this t_0 is chosen as the maximum of e^{-lambda_* t}||PZ(t)|| with lambda_* = T^{-1} log N -> infinity; the weight costs only a factor N. Then |D_bS(p)| >= 2c_q|p|^{2q-3}|b|, with c_q = (q+1)q(q-1) > 0 exactly for p != 3, and (T5) says that p is rarely small.

**Plausibility.** One may ask how a failure probability that is smaller than every power of the cut-off can hold, since for a finite dimensional observed system one would expect a power. The answer is that Z(0) is small in *all* modes, also in the M^{2-c} hidden modes near 7M in the block, and these are many more conditions than the M^{2-c_1+8b} parameters which describe the observed path. I found no contradiction with what is known: for p < 5 the sup bound sup|u| ~ (log theta)^{2/(p+3)} gives a growth theta^{o(1)} of the linearised flow, so (N*) is trivially true there; for p = 7 it allows exp(C(log theta)^{6/5}), which is larger than every power of theta, so (N*) is a real statement there.

## 5. (b) Test cases

* **p = 3.** S = d_z^3 f = 0. The form B_0 is zero, Prop. 8.1 fails, and the method gives nothing. All other statements remain true. (N*) is true for p = 3 for another reason. Nothing false is proved.
* **Z = iu** (gauge symmetry; solves the linearised equation). Then z = ip, v' = 2Re(d_zV(p) i p) = 0 for the slow part; with the exact phases the relation Z_i = i alpha_i^T u_i forces alpha_i^T = 1 for all i, so the coefficient of 7.7 is D_{ip}S + i(1+1+1-1)S = -2iS + 2iS = 0. In (3.11): alpha^0 = -1, beta = -2, z + (i/2) beta p = ip - ip = 0. This tests the signs in (3.5), (3.11), (7.5), (7.6), (7.8) sharply: each single wrong sign gives a multiple of S which is not zero.
* **Z = u_x.** Here Z_i = i k_i u_i; the coefficient is d_x[S(p)] + i(6 - 2 + 3 - 7)M S(p) = d_x[S(p)] for the central frequencies, and with the exact frequencies the integrand is the total derivative d_x[S(p) w_6 w_{-2} w_3 conj(w_7)]. Its integral is zero, as it must be.
* **Z = u_t.** Z_i = -i(k_i^2 + V_0)u_i; 36 + 4 + 9 - 49 = 0, and the remaining term -i(3-1)V_0 S combines with d_t of S(p) (S has the gauge weight 2) to a total time derivative. Zero again. (u_x and u_t are not in the size class (3.8); these two are tests of the algebra only.)
* **Linear equation with a random potential** (u is a free wave and the potential does not depend on Z): then the outgoing wave carries no phase of its own, the term with alpha_7 is absent, the coefficient is D_{z + (i/2) beta' p}S with beta' = alpha_6^0 + alpha_{-2}^0 + alpha_3^0, and the argument works in the same way. For U = 0 the L^2 norm of Z is conserved and Z(0) = 0 implies Z = 0; no contradiction.

## 6. (c) Second derivation of the main term

**Derivation from the resonant system.** Take a slow field p(t,x) and four wave packets w_6, w_3, w_{-2}, w_7. The resonant part of the energy is H_int = int Re( S(p) w_6 w_3 w_{-2} conj(w_7) ) dx with S = d_z^3 f. Linearise along (z; Z_6, Z_3, Z_{-2}, Z_7):

```text
i Z_{7,t} + Z_{7,xx} = v' w_7 + D_zS w_6w_3w_{-2} + S (Z_6w_3w_{-2} + w_6Z_3w_{-2} + w_6w_3Z_{-2}),  v' = 2Re(d_zV(p) z),
Z_i = i alpha_i^T w_i for i = 6, 3, -2 (from i Z_{i,t} + Z_{i,xx} = v' w_i and Z_i(T) = 0),
w_7(t) = (free part) - i int_0^t S(t-s) S(p)w_6w_3w_{-2} ds.
```

The term v' w_7 is integrated by parts in time, v' = -(transport derivative of alpha_7^T), and gives -i alpha_7^T S w_6w_3w_{-2}. With Z_7(T) = 0:

```text
Z_7(0) = i int_0^T S(-s) P_7[ { D_zS + i(alpha_6^T + alpha_3^T + alpha_{-2}^T - alpha_7^T) S } w_6w_3w_{-2} ] ds + (free part of w_7).
```

So <i Z_7(0), psi> = -Re iint A w_6w_3w_{-2} conj(S psi), D(P^(1) - P^(0)) = -B_0, and with alpha_i^T = -alpha_i^0 the coefficient is A = D_zS - i beta S. This is (7.1), (3.11) and the formula of 7.7, with all signs.

**Numerical test** (`main_term.cpp`, `main_term_L.cpp`, `main_term_L2.cpp`; evidence only). The high modes solve the full equation of degree p with a prescribed slow path (p, z) and Z(T) = 0; the coefficient of e^{i7Mx} in Z(0), divided by the three amplitudes, is compared with i int_0^T mean_x A dt.

| case | M | absolute value | difference |
|---|---|---|---|
| p = 5, period 2 pi | 16 | 1.78 | 6.0e-3 |
| p = 5, period 2 pi | 32 | 1.78 | 2.0e-3 |
| p = 7, period 2 pi | 16 | 10.7 | 3.9e-2 |
| p = 7, period 2 pi | 32 | 10.7 | 6e-3 |
| p = 5, slow modes n/L, four different phases alpha_i | 8, 12, 16 | | relative 0.3 %, 0.1 %, 0.1 % |

With the opposite sign of the phases, or with +alpha_7, the formula fails by 10 to 100 times the error.

**Exact identities, numerical test** (`identities_test.py`; evidence only). The signs, the adjoints and the jumps at the times t_j in Lemma 5.2 and (7.3) are tested in a Galerkin system: p = 5, the modes |n| <= 8 on the circle of length 2 pi, O with the symbol 1, 1, 1/2, 0 for |n| = 0, 1, 2, >= 3, five times t_j, arbitrary smooth paths u^(nu), Z^(nu).

| identity | left side | right side | difference |
|---|---|---|---|
| Lemma 5.2 (a) with one and the same A and with Z(0), r' kept: P_psi = <iZ(0), psi> + <<r', zeta>> | -0.02241259 | -0.02241259 | 2.5e-11 |
| Lemma 5.2 (b): D_{e'}P_psi(e) (finite difference) = -<<D^2N(u)[xi, ZZ], zeta>> | 0.03910348 | 0.03910356 | 8e-8 |
| (7.3): q^(1) - q^(0) = I + II + III (= 9.895 - 3.436 + 6.370) | 12.8285977 | 12.8285979 | 2e-7 |

**Is a term of the order of B_0 forgotten in Section 7? Numerical test with full random data** (`packet_test2.cpp`; evidence only). p = 5, circle of length 2 pi L. The modes k = -1, 0, 1 of u and Z are prescribed smooth paths; all other modes |k| <= 10M solve the full equation and the full linearised equation with Z(T) = 0, T = 1/2. The data are half of the Gaussian free field in all modes |k| <= 9M, with two independent copies in the band 6M +- W. The complete matrix q^(1) - q^(0) (e' in the band 3M +- W, psi in the band 7M +- 2W, W = M/8) is compared with B_0; the relative error is ||q^(1)-q^(0)-B_0|| / ||B_0|| in the Hilbert-Schmidt norm, with p, z = the modes |k| <= M/4 and with the phases alpha_i(t,x) of (3.11). Last column: the same if also the phases of the small transitions in the four free waves are put into B_0; the text claims that their influence is about M^{-1/2} relative to B_0. Measured: 0.03 to 0.36 at M = 8 and 16, 0.11 at M = 24 (L = 4), 0.04 at M = 32 (L = 2); it is larger on longer circles, where the slow field itself is larger.

| L | M | samples | relative error (median) | projection on B_0 | relative error, with the phases of the small transitions |
|---|---|---|---|---|---|
| 1 | 8 | 3 | 0.43 | 0.91 to 1.09 | 0.44 |
| 1 | 16 | 3 | 0.24 | 0.96 to 1.00 | 0.25 |
| 1 | 32 | 1 | 0.14 (means of the phases only) | 1.00 | |
| 2 | 8 | 3 | 0.75 | 0.88 to 1.02 | 0.62 |
| 2 | 16 | 3 | 0.31 | 0.96 to 0.99 | 0.31 |
| 2 | 32 | 1 | 0.22 | 0.99 | 0.22 |
| 4 | 8 | 3 | 0.49 | 0.91 to 0.96 | 0.42 |
| 4 | 16 | 2 | 0.44 (0.50 and 0.38) | 0.91, 0.96 | 0.31 (0.37 and 0.25; projection 0.98, 1.00) |
| 4 | 24 | 1 | 0.26 | 0.99 | 0.24 |

The error decreases when M grows and the projection tends to 1, although ||q^(0)|| alone is 1.2 to 4.8 times ||B_0||: the difference of the two copies does what the text says. For the full free field (amplitude 1, L = 1) the error is 0.6 to 2.0 at M = 8 and 0.54 to 0.73 at M = 16, with the projections 0.96 to 1.00 at M = 16. So there is no sign of a forgotten resonance. (The exponents c, c'' of the text can not be seen at such M.)

## 7. (d) Power counting by a program

`powers.py`, `powers_sec6_7.py`, `powers_sec7.py`: exponents of M are linear forms in c'', c_5, c, b, c_1, c_3, compared in the lexicographic order of the hierarchy c'' << c_5 << c << b << c_1 << c_3.

| quantity | exponent of M |
|---|---|
| a, eta | -1/2 - c/2, -c/2 |
| H = M^{-1/2}a^2 | -3/2 - c |
| kappa_B = a^2M^{-4} | -5 - c |
| h^2 | 2H, up to N^{-C} |
| expectation of the trace norm of b | (MW)^{1/2}H: -1/2 - 3c/2 |
| s = H (MW)^{-1/2} | -5/2 - c/2 |
| r | 2 - c - Cc'' |
| varsigma = delta M^{-1}s | -4 + c_3 - c/2 |
| varsigma sqrt r | -3 + c_3 - c |
| epsilon_0 | -3 + 4c_1 |
| **epsilon_0/(varsigma sqrt r)** | **-c_3 + 4c_1 + c + Cc'' < 0** |
| cells (4.4) against r | 2 - c_1 + 8b < 2 - c - Cc'' |
| largest e = G_3[g^3]-G_3[g_*^3] | delta eta: -1/2 + c_3 - c/2, inside of the ball r_B: -1/2 + 2c_3 |

All these agree with the text. *Prop. 6.1:* every piece is <= -3 + 3c_1 + 3c_5, needed -3 + 4c_1. *Section 7:* all terms are below M^{-c/20}H; the smallest margins are c/80 (phase approximations M^{-c/16} against M^{-c/20}), b/2 - c/20 (one extra slow wave y >= n_1), b/2 - 11c/20 - 3c_5 (slaved and low modes), then 1/4 - 11c/20 (sharp parts). *Closure of Table 7.2:* fixed point iteration over all blocks (`closure_table72.py`, `closure_table72_b.py`), for operator and Hilbert-Schmidt norms, with my own list of vertex bounds: stable, no entry is violated.

**Single estimates which destroy the proof if they are worse by M^{1/4} or M^{c_3}, in order of risk.**
1. Lemma 3.4 with (d5) and 6.5 (E). The pair h, Z_h alone has the size Lambda_6^{-1}; without the cancellation 6.5 (E) gives M^{-5/2+2c_1+c_5} instead of M^{-3+4c_1}.
2. (T3) with the exact centring |h|^2 - 4s', together with Lemma 6.2 and 6.5 (D). Without the centring only Lambda_6^{-1} is available. Lemma 6.2 is saturated at Lambda_6^{-3/2}; the room is M^{c_1} only. Remark 2.1a belongs to this item.
3. 7.6 item 2 (small transitions from 3M to the region near 3M) with (7.2), (h3) and (7.7). The direct bound HS(zeta_{N_7'}) op(C^sm) = M^{-3/2-c/2+2c_5} is larger than H. Only the expansion (7.2) saves this term.
4. The edge windows of P^flat and (d6).
5. The slaved low modes: n_1^{-3/2} in (7.4), n_1^{-1/2} in the row Delta Z.
6. The phase approximations M^{-c/16} (Lemma 3.3, Lemma 7.2 (d), (e)).
7. (h1) and the lower bound of B_0; any loss M^{c_3} in delta, s or r.

Not in this list: the bound of d in Lemma 7.3 has the room M^{1/2-2c_1-2c}; only the loss of the whole factor (Lambda_6/M)^{1/2} (3.2) would be fatal.

**The first three in detail.**

*1. Lemma 3.4: correct.* Step 1: after removing v_1'h_g the source of Z_{h,g} is <= g^{-1/2}(g^{-1/4} + (g m')^{-1/2}). Step 2: W_g - i 𝖺h_g is controlled by Lemma 2.6 and by the local bound sup_{Q'}|v_1'|^2 <= m'||v_1'||^2, which gives (m'M)^{1/2}g^{-1/4} and (m'M)^{1/2}W^{-1/2}; this is saturated at Lambda_6^{-1}M^{-1/2+c_1}. Step 3: 2Re(conj(H) i 𝖺H) = i( conj(H)𝖺H - H conj(𝖺H) ); the two sums run over the same set {k + j' - l = j}, the coefficients agree because v_{-j'} = conj(v_{j'}), and the quotient of the exponentials is e^{-2i tau j'j}. For |j| <= j_* = M^{3c_1}, |j'| <= m' = M^{-1+c_1} the difference is <= j_* m' = M^{-1+4c_1}. So the reality of v_1' and the restriction to low frequencies of the pair are used, and both are available in 6.5 (E): the pair is multiplied by D_zeta V, whose frequencies >= j_* are treated with the phase j_0 Lambda_6 >= M^{2+c_1}.

*Numerical tests.* (i) `lemma34_test.py`: low part 2 to 6e-4 for real v_1', and 0.1 to 0.8 for complex v_1'. (ii) `pair_hZh.py`, `pair_hZh_L.py`: the full equation with Gaussian data on the circle of length 2 pi L, Z(0) = 0, source of Z in the modes |n| <= 1, h = P_{>Lambda}u, Z_h = P_{>Lambda}Z, T = 1/2. Quotient of the parts |n| <= 2 of 2Re(conj(h)Z_h) and 2Im(conj(h)Z_h); the second one has the trivial size:

| Lambda | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| p = 5, L = 1, K = 512 | | | 1.1e-2 | 3.5e-3 | 9.2e-4 | 2.5e-4 |
| p = 5, L = 8, K = 256 | 0.21 | 8.4e-2 | 5.7e-2 | 1.1e-2 | 3.4e-3 | 1.1e-3 |
| p = 5, L = 32, K = 128 | 0.22 | 0.12 | 4.4e-2 | 1.6e-2 | 1.1e-2 | |
| p = 7, L = 8, K = 128 | 0.17 | 0.17 | 9.0e-2 | 3.7e-2 | 1.6e-2 | |

So the cancellation is real, for p = 7 and on long circles, too. The lemma needs only a quotient of about Lambda^{-1/4}.

*2. The pair |h|^2 - 4s': correct.* s' = (1/4)E|h|^2 is a number that depends on Lambda_6 only, and f^flat = e^{s' Laplace}f_theta removes exactly (1/2)(4s')(V_theta - V_0); the terms of second order in s' count as four big waves. (T3) gives |P_{<=m}(|h|^2 - 4s')| <= Lambda_6^{-3/2}m^{1/2} up to m ~ Lambda_6; I derived it from (1.6) of [C]: the gradient of int K|w|^2 is 2 m_1(D)*[K w], which gives g^{-1} from the covariance and g^{-1/2} from w, and ||K_m|| ~ m^{1/2}. In Lemma 6.2 all cases (three big waves; two big waves of the same or of different type; H big) give Lambda_6^{-3/2} and no case is missing: with exactly two big factors of different type and |k-l| ~ j_0 the alternative (6.3) is exhaustive.

*Numerical test of Section 6 as a whole* (`trunc_test.cpp`, `trunc_eval.py`; evidence only). Truth: all modes 2 <= |k| <= K solve the full equation and the full linearised equation with Z(T) = 0, T = 1/2; the modes |k| <= 1 of u and Z are prescribed paths; the data are the Gaussian free field. Model: only the modes |k| <= Lambda, with f^flat = e^{s' Laplace}f, 4s' = E|P_{>Lambda}u|^2. The table shows the error of the model for the trace Z(0): root mean square over the modes 3 <= |k| <= 7, geometric mean over the samples; in brackets the same for the model without the renormalisation (s' = 0).

| case | samples | Lambda = 16 | 32 | 64 | 128 | slope |
|---|---|---|---|---|---|---|
| p = 5, L = 1, K = 512 | 8 | 2.7e-3 (1.5e-2) | 6.6e-4 (6.9e-3) | 1.5e-4 (3.4e-3) | 2.2e-5 (1.5e-3) | -2.3 (-1.1) |
| p = 5, L = 4, K = 256 | 6 | 7.6e-3 (4.4e-2) | 1.2e-3 (2.2e-2) | 3.6e-4 (9.9e-3) | | -2.2 (-1.1) |
| p = 7, L = 1, K = 256 | 8 | 3.7e-2 (1.3e-1) | 7.2e-3 (6.0e-2) | 1.8e-3 (2.8e-2) | | -2.2 (-1.1) |

So in this range the error of the renormalised model decays faster than the claimed Lambda^{-3/2}, and without the renormalisation only like Lambda^{-1}. (For the modes 12 to 20 the slopes from Lambda = 32 to 64 are -2.6 for p = 5 and -2.3 for p = 7, without the renormalisation -1.2 and -1.3.) For very large Lambda the slope must become -3/2, because the mean of |h|^2 - 4s' over the circle has the size Lambda^{-3/2}. This test contains the pair h, Z_h, the centring and the truncation together; no term of the size Lambda^{-1} is left over.

*3. 7.6 item 2: correct.* zeta_U, U near 3M, is written by (7.2) as the result of one more vertex A_{U beta}zeta_beta. For beta = U_7 a single big wave (4M or 10M) is not resonant, and (h3) gives M^{1/2}M^{-2} a M^{c_5}; two big waves give by (h1) M^{-1/2}M^{-1/2} a M^{-1/2+c_5}. All others are smaller. Every bound is <= M^{-1/4}H M^{Cc}. The use of (h3) is legitimate, because omega^C is of the form D^*H_1 with ||H_1||_{L^2} <= a M^{c_5} by the second bound of (7.7).

**Item 7, numerical test** (`sv_test.cpp`, `sv_eval.py`; evidence only): the form B_0 for a slow coefficient with three modes, (M,W) from (16,4) to (48,12), T = 1/2. With H = M^{-1/2}a^2||A||_{L^2} and s_0 = H(MW)^{-1/2}: Hilbert-Schmidt norm 0.33 to 0.37 H, largest singular value 0.38 to 0.43 s_0, trace norm 0.52 to 0.59 (MW)^{1/2}H, number of singular values >= 0.2 s_0: 1.0 to 1.3 times MW. All these quotients are constant when M grows, as Prop. 8.1 says.

## 8. (e) Cells against collisions

Question: is information on the waves in |x-x_Q| <= Lambda used which is not contained in the cell? **No.** What is used, and where it comes from:
* the low modes of u and Z at the grid times: the cell. Between the grid times the low modes of two truths of the cell differ by at most n_1^{-3} by (2.6); this is what 7.2 (e), 7.7 and (7.7) use, and nothing stronger is used;
* the waves with frequencies between n_1 and Lambda_6 at time 0 outside of the two bands: they are fixed by rho. Inside of the bands they are g^1_nu, g^3, which are fixed or are the variables of integration; G_1 and G_3 are localised near Q. So the initial data of u' and u_* in |x-x_Q| <= Lambda differ only by e (5.5);
* the modes of Z' above n_1: not in the cell, but determined by u' and the low modes through (5.4), since Z'(T) = 0;
* the waves above Lambda_6: not known, and nowhere assumed to be known. They enter only through bounds which hold for every typical trajectory, separately for u' and u_* (Phi(u') and Phi(u_*) in (6.4), the bounds of T_2). This is the reason for the threshold Lambda_6^{-3/2} and for the condition Lambda_6 M^{2c''} << Lambda;
* A_n, v_2: from the representative pair and rho, hence independent of g_0^1, g_1^1, g^3. The truths (u_\*^(nu), Z_\*^(nu)) depend on g_\*^3 and on (g_0^1, g_1^1), but they are fixed before the measure of the set of all g^3 is estimated.
The numbers of cells are counted correctly: 2 fields, J_1 + 1 times, C Lambda n_1 coefficients each.

## 9. (f) Section 11, status sentences, Theorem 3

* *Theorem 3* is stated correctly. It is exactly the conclusion of Theorem 1 of [C]: weak convergence on C([0,T] x R) with the locally uniform topology, full sequence L = 2^k, distributional solution, Law(u(t)) = mu for every t. T < 1 follows by restriction. sigma = min(sigma_p, 1/100) (corr. 75).
* *Section 10.* I searched [C] by a program for every occurrence of N, J, epsilon, K and kappa and compared with the list of Section 10. With corrections 70 and 72 the list is complete: Lemma 2; (3.4), (3.6)-(3.10); (H1); (4.2); the end of the proof of Lemma 7; 4.4 (epsilon, N^2, K^2, (JN)^{1/2}); 4.5 (J intervals); Section 5 (definition of q, (5.1)-(5.3)); the sum over the blocks in 6.4. The three new conditions in Lemma 2 hold since l^C <= N^{1/100}. The sum over dyadic theta_i gives C(log L)^{-3}, which is summable over L = 2^k in the way [C] needs. I also compared Section 10 with the author's corrections of [C] (25 entries, see Section 2); they are compatible: (H1) with (T4) at the time 0 only, the set {q >= 1}, the new count in the remark on the propagators (theta^{sigma/2}J^2N^2 only decreases with the new N). For the sharp restriction to the modes <= 2 Theta (no. 17 there) one now needs (T1) with the loss l in place of theta^kappa; Lemma 1.2 of [N] gives it, because its multipliers may be sharp cut-offs (only the L^1 norm <= C log theta of the kernel is used).
* *"For p = 5 this is contained in the theorem of Bringmann and Staffilani"*: true. Their Theorem 1.1 has 3 <= p <= 5, L dyadic, almost sure convergence, a distributional solution, and invariance. *"for p <= 6 in RESULT-LARGER-P.md"*: this is what that file claims; I did not audit it.
* *"New for p = 7, 9, ..."*: the new statement is the convergence of the full sequence, i.e. one limit law. Existence of a solution with the law mu at every time, and convergence of a subsequence, were known; corr. 74 says this correctly (3.6). A short search of arXiv on 31 December 2026 showed no result on the full sequence for p >= 7; this is no proof of novelty.
* *"stationary and invariant in the sense Law(u(t)) = mu"*: true. Stationarity in time of the whole law follows because the periodic laws are stationary and the whole sequence converges.
* *Not claimed, and rightly so*: convergence in probability, uniqueness for given data, a flow map, powers that are not odd.
* *Draft of a text for the problem sheet* (not used in this form; not part of this audit, I only compared its mathematical sentences with Theorem 3). The new item 5, the new sentences under "Method" and "What remains open" are correct and not too strong. One point: at three places the words "(new for p >= 7)" stand after "the limit is the law of a solution whose law at every time is the Gibbs measure". The existence of such a solution was known (3.6); only the convergence of the full sequence is new. Better: "the laws of the periodic solutions converge (new for p >= 7), and the limit is the law of a solution whose law at every time is the Gibbs measure". The sentences on the number and the results of the audits I cannot check.
* Theorem 2 claims less than is proved (the proof gives about 1 - 3 theta^{-1/2}). No mathematical sentence is stronger than what is proved. The sentences on the state of the text must be rewritten, see 3.8.

## 10. The author's corrections

I checked all 154 entries against my own derivations. *Derived:* all except 6, 38, 105, 109, 129, 153, 154. *Checked with less detail:* 6 (only as far as Lemma 1.1 (a), (b) are concerned), 38, 129 (measurability), and 105, 109, 153, 154, which refer to [C]. I found no error in this state; the only error in an earlier state (no. 50, see 3.4) has been repaired.

*The 45 new entries (110 to 154) and the 25 changed ones.* No statement that is used changes, except that (T1), Lemma 2.1 and Lemma 2.5 are now stated more precisely. The ones which repair something in a proof, each re-derived:
* 118: Lemma 2.5 only for frequencies <= 4L. All uses are in this range, since 4 Lambda_6 <= L.
* 123: in Step 1 of Lemma 3.4 the modes Z_k with k >= 8g come with a wave of u of a frequency >= k/(8p); the sum over k is <= g^{-1+kappa_0} <= g^{-3/4}, which is what is needed.
* 126: in (3.10) and in the proof of Lemma 3.5 only powers of N may be lost, not M^{Cc''}. True, because sum_Q varpi_Q <= C/c'' and the loss for the block k is (1+log k)^2 with k <= CN^4.
* 127: the upper bound in Lemma 3.5 follows from |A| <= l^C(|z|+|beta|), (d2), (d4).
* 135: the outer part of U_7 has the same Hilbert-Schmidt bound as N_7', since every path to it needs a big wave or a visit of s, L, f_k; so small transitions from it to N_7' do no harm.
* 139: Delta Z in s_k from e~_L Z needs for k >= 16n_1 a further factor of the size k^{-1/2}; then n_1^{-3/2}k^{-1/2} <= (kn_1)^{-1/2}.
* 142, 143: see 3.7.
* 147: S(-t)Delta Z_L has <= Cn_1^6 jumps of the size aM^{c_5}n_1^{-7/2}; so its part with modulation > Omega is <= Omega^{-1}aM^{c_5}n_1^{5/2} in L^1_tL^2_x, and Bernstein's inequality is applied after the multiplication with the other waves. With Omega = cjM_- one gets aM^{-1+Cc_5}j^{-1/2}n_1^{5/2}, which is enough for jM >= n_1^3; for smaller j the sup bound is enough.
* New sentences in 53, 56, 90, 91: the Hilbert-Schmidt entry of zeta in s_k for all k; the conjugated transitions; the part of e~ in U_6 outside of the window, <= eta M^{-1+c}; sup|s| <= Lambda_6^{-1/2}. All correct.

*Found by me before I read the corrections:* 15, 19, 21, 22, 24, 29, 32, 41, 43, 47 (the first half and the neighbours of N), 67, 87, 98, 108, 142 and 143 (3.7), a part of 1 (end points only), and the wrong entry in an earlier state of 50. *Not found by me:* the main point of 1-4; 84; 91 and 94; 118, 123, 126, 127, 135, 139, 147; and 7, 8, 11, 12, 14, 16, 17, 25, 30, 31, 36, 37, 42, 44, 45, 48, 49, 51-54, 56, 78, 80, 82, 97.

## 11. The author's list of 14 places

| no. | result |
|---|---|
| 1 | (T2), (T3) correct. Remark 2.1a (i) wrong in v2, repaired by corr. 1-4; (ii) correct. The new sentence of corr. 107 is correct |
| 2 | correct; derived, weights also checked numerically |
| 3 | correct |
| 4 | correct; derived in full, tested numerically |
| 5 | correct with (3.7), (d6) for w <= (3/4)Lambda_6 and (d3), (d4) for the lengths up to 1000W |
| 6 | correct; no hidden dependence |
| 7 | correct; M^{-1/2+2c_3(p-1)} <= M^{-2/5} |
| 8 | the case lists are complete; the room is only M^{c_1}; corr. 42-45 and 84 are needed |
| 9 | the powers of n_1 are correct; neighbour blocks repaired by corr. 47-53; parts which are not localised repaired by corr. 91, 94 |
| 10 | no further resonance. Phases of the other sign patterns: 8, -24, 176, 6, 38, -162, 350 times M^2. Lists of block pairs complete (25 pairs in 7.5 and in 7.6) |
| 11 | correct with corr. 56 |
| 12 | correct; the map (k_1, k_2) -> (k, l) = (3M - kappa_1/4 - 9 kappa_2/4, 7M + 3 kappa_1/4 - 5 kappa_2/4) re-derived |
| 13 | correct; D_0 depends on p and c_3 only |
| 14 | complete with corr. 70, 72 |

## 12. Files

In `checks/non-degeneracy-6`: the programs `main_term.cpp`, `main_term_L.cpp`, `main_term_L2.cpp`, `powers.py`, `powers_sec6_7.py`, `powers_sec7.py`, `weights.py`, `closure_table72.py`, `closure_table72_b.py`, `lemma34_test.py`, `pair_hZh.py`, `pair_hZh_L.py`, `sv_test.cpp`, `sv_eval.py`, `identities_test.py`, `packet_test.cpp`, `packet_test2.cpp`, `trunc_test.cpp`, `trunc_eval.py`; their outputs `..._output.txt`.
