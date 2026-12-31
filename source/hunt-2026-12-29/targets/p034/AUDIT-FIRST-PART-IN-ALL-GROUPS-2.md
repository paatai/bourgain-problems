*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-FIRST-PART-IN-ALL-GROUPS.md`: Sections 1 and 4 to 8, that is, the results, Theorems 2 and 3, the quotations and the literature; Sections 0, 2 and 3 were read, too. The verdict is VALID WITH MINOR FIXES: no error and no gap. The findings F1 to F10 (wording, references, credits) are carried out in the published version; for F6, F9 and F10 the author used his own words. The audited text had another file name, similar to that of the note which is named in F7. The pointers of Section 10 were added to the older notes. Section 7 contains second derivations of Lemma 6 and of the last steps of Theorems 2 and 3, written with knowledge of the text. The same agent wrote `AUDIT-QUESTION-Q-2.md` and `AUDIT-WHERE-THE-METHOD-STOPS-FOR-Z.md`. The programs and their outputs are in `checks/first-part-in-all-groups-2/`. sha256 of the original report: 89fa99d568b743fac9c5efc32ff5de447496a275fbcc055da443a1d43e34db59.*

# Audit of `NOTE-FIRST-PART-IN-ALL-GROUPS.md` (second report): Sections 1 and 4 to 8

Second of two auditors, 31 December 2026. Written by an AI agent. No human has checked this report.

**Text:** the audited version of `NOTE-FIRST-PART-IN-ALL-GROUPS.md` (57140 bytes, sha256 `44bd1e4fd023928dd12cc18d5605583c747c304ced3365ae8582ff35acd11da3`), "The first part of the method holds in all compact abelian groups, also with torsion". The names [BE], [SF], [Q], [W], [TR], [FF] are those of the note. I used these notes in the versions which are public today (31 December 2026).

**My part:** Sections 4 and 5 line by line; Sections 1, 6, 7, 8; attempts to break Theorem 1; the pointers in the older notes. Sections 0, 2 and 3 are the part of the first auditor. I read them line by line all the same, because the attempts to break Theorem 1 make no sense otherwise. I have not seen the report of the first auditor. Theorem Q of [Q] and Proposition C (a) of [SF] are taken as given; I checked that they are quoted correctly and used under their hypotheses.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Section 1: Theorems 1, 2, 3 as stated; the comparison with (I) of [W] | VALID (one sentence of the text: F3) |
| 4.1: existence, uniqueness and full support of $`\nu^M`$; (a), (b), (c); (4.1) | VALID |
| **Lemma 5** | VALID |
| (4.2), (4.3), **Lemma 6** | VALID |
| **Lemma 7**, (4.4) | VALID |
| **Lemma 8**, (4.5) | VALID |
| (4.6), both expectations | VALID |
| (4.7), the comparison argument, $`C_2`$, $`\beta_0`$, **Theorem 2** | VALID |
| Section 5.1, **Theorem 3** | VALID |
| Section 5.2: the sentences on [TR] and [W], and the conditional statement "if (II) holds for all finite abelian groups ..." | VALID (last sentence of the section: F4) |
| Section 6 | VALID (one addition: F7) |
| Section 7 | VALID WITH MINOR FIXES (F5, F6, F8, F9) |
| Section 8 | VALID (I ran both programs again, with the same results) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

**I found no error and no gap.** The proofs of Theorems 2 and 3 are complete, given Theorem 1. All attempts to break Theorem 1 failed, and it is compatible with the lower bounds for the entropy which I can prove (Section 6). In Sections 0, 2 and 3, which are not my part, I found no error either. All fixes concern wording, references and credit; none of them changes a statement or a step of a proof. **From my side the note can be published after the changes F1 to F9.** F10 is optional.

## 2. Findings

Every old text occurs exactly once in the note (checked by a program). "Minor" means: no theorem and no proof is affected.

**F1 ("In plain words", third sentence; minor).** How few relations are needed depends on $`\delta`$, since $`\beta_0`$ depends on $`\delta`$. The present wording can be read as if one hypothesis on $`A`$ would serve for all $`\delta`$.

Old:

````
The first part treats finite sets $A$ of characters with few relations: for every $\delta>0$ it finds a probability measure
````

New:

````
The first part treats finite sets $A$ of characters with few relations: for every $\delta>0$ it finds, if the relations are few enough (how few depends on $\delta$), a probability measure
````

**F2 (list of the quoted notes; minor).** The published file has another name.

Old:

````
[W] = `WHERE-THE-METHOD-STOPS-FOR-Z.md`
````

New:

````
[W] = `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`
````

**F3 (Section 1, after Theorem 1; minor).** Theorem 1 is not a special case of Proposition 4. One needs (0.4) and the choice of $`S'`$ and $`S`$ in Section 3.

Old:

````
It is a special case of Proposition 4 in Section 2.4, which holds for arbitrary sets $S'\subset S$ of characters.
````

New:

````
It follows from Proposition 4 in Section 2.4, which holds for arbitrary sets $S'\subset S$ of characters, by a suitable choice of $S'$ and $S$ (Section 3).
````

**F4 (Section 5.2, last sentence; minor).** The proof is not independent of [SF] and [Q].

Old:

````
it does not use Lemma 4 of [SF].
````

New:

````
it does not use Lemma 4 of [SF], but it uses Theorem Q and Proposition C (a), too.
````

**F5 (Section 4, "What is different from [SF]", (2); credit; minor).** The word "Therefore" suggests that $`c`$ and $`\frac1{2\kappa^2d}`$ come from the new weight. The same form is possible with the old weight.

Old:

````
and $C_1$ in place of $C_F$; the bound
````

New:

````
and $C_1$ in place of $C_F$ ($c$ and $\frac1{2\kappa^2d}$ are possible in [SF], too; see the remark after the proof of Lemma 4 there, which is due to its first auditor); the bound
````

**F6 (Section 7, first paragraph; credit; minor).** A sketch of the same limit argument is already in this collection.

Old:

````
The transfer between groups by restriction to finite subgroups and weak limits (Section 5.1) is a standard argument.
````

New:

````
The transfer between groups by restriction to finite subgroups and weak limits (Section 5.1) is a standard argument; for the groups $\mathbb Z/p$ and $\mathbb Z$, also with $\beta_0/2$ in place of $\beta_0$, it is sketched in `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`, Section 3 (d). The same report shows by an example that Lemma 4 of [SF] does not hold in all groups (W3 there); this is why another weight is needed here.
````

**F7 (Section 6; a pointer that helps the reader; minor).** The collection contains a note with a similar name and another subject.

Old:

````
**the question of Pigno and Saeki is open for $\mathbb Z$ and, as far as I know, for every group of unbounded exponent.**
````

New:

````
**the question of Pigno and Saeki is open for $\mathbb Z$ and, as far as I know, for every group of unbounded exponent.** (If the answer is yes for one group of unbounded exponent, then it is yes for $\mathbb Z$; this is Theorem A of `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`, a note with a similar name, which is about the whole question.)
````

**F8 (Section 7, "Radial isotropic position"; minor).** [SF], Section 7, quotes a third source for the same position, which is missing here.

Old:

````
$\int\log\langle Rv,v\rangle\,d\nu-\frac1n\log\det R$.
````

New:

````
$\int\log\langle Rv,v\rangle\,d\nu-\frac1n\log\det R$. For finite sets of vectors the equation for this position is also that of Tyler's M-estimator (D. E. Tyler, Ann. Statist. 15 (1987); see [SF], Section 7).
````

**F9 (Section 7, "Prescribed diagonals"; minor).** Both statements which the author has not checked are true, and they are known. The reservation can go, and the credit should be definite. References and a short proof are in Section 8.

Old:

````
The maximiser should be the lexicographically optimal base with respect to $\nu$ of S. Fujishige (Math. Oper. Res. 5 (1980)), and the sets $\{\rho=\mathrm{const}\}$ in (2.6) should be unions of the pieces of the so-called principal partition. I have not checked these last two statements in detail, and they are not used. They suggest that the part of Lemma 2 and of (2.6) which concerns the numbers $\rho(x)$ is known in another language.
````

New:

````
The maximiser is the lexicographically optimal base with respect to $\nu$ of S. Fujishige (Math. Oper. Res. 5 (1980)). This is a special case of a theorem of K. Nagano and K. Aihara (Japan J. Indust. Appl. Math. 29 (2012); quoted as Theorem 1 in K. Nagano, Y. Kawahara, arXiv:1309.6850v1); for base polytopes of matroids see also H. Truong, P. Poggi-Corradini, arXiv:2604.11946v1, Theorem 4.3. The sets $\{\rho=\mathrm{const}\}$ in (2.6) are the differences of the chain of tight sets which belongs to this base, and so they are unions of pieces of the so-called principal partition (Fujishige's survey, Theorems 15 to 19). So the part of Lemma 2 and of (2.6) which concerns the numbers $\rho(x)$ is known in another language. None of this is used. (References and a short proof: second audit report, Section 8.)
````

**F10 (Section 7, "Matrix scaling"; optional).** There is work on what happens if the optimum is not attained. This is the situation of the present note.

Old:

````
but here the matrix depends on the weight in a nonlinear way.
````

New:

````
but here the matrix depends on the weight in a nonlinear way. If the scaling problem has no solution, its limits are studied as well: K. Hayashi, H. Hirai, K. Sakabe (arXiv:2204.07425) relate the limit of Sinkhorn's iteration to the principal partition, and H. Hirai, K. Sakabe (arXiv:2404.09746) treat the general problem of unbounded convex functions, with operator scaling as an application.
````

**List of sources.** With F8 and F9 (and F10) add:

* D. E. Tyler, *A distribution-free M-estimator of multivariate scatter*, Ann. Statist. 15 (1987), no. 1, 234–251, doi:10.1214/aos/1176350263.
* K. Nagano, K. Aihara, *Equivalence of convex minimization problems over base polytopes*, Japan J. Indust. Appl. Math. 29 (2012), no. 3, 519–534, doi:10.1007/s13160-012-0083-z (not read; quoted from the next paper).
* K. Nagano, Y. Kawahara, *Structured convex optimization under submodular constraints*, arXiv:1309.6850v1 (26 September 2013).
* H. Truong, P. Poggi-Corradini, *Base modulus for matroid truncation, strength, and fractional arboricity*, arXiv:2604.11946v1 (13 April 2026).
* S. Fujishige, *Theory of principal partitions revisited*, in: W. Cook, L. Lovász, J. Vygen (eds.), Research Trends in Combinatorial Optimization, Springer 2009, 127–162, doi:10.1007/978-3-540-76796-1_7 (the note mentions the preprint after the list; it should be in the list).
* (F10) K. Hayashi, H. Hirai, K. Sakabe, *Finding Hall blockers by matrix scaling*, arXiv:2204.07425. H. Hirai, K. Sakabe, *Gradient descent for unbounded convex functions on Hadamard manifolds and its applications to scaling problems*, arXiv:2404.09746v4.

The status line has to be brought up to date when the note is published.

## 3. Section 4 line by line

**4.1, maximiser.** $`P_\delta(G)`$ is convex, compact (closed in the simplex of the probability measures on a finite set) and contains $`dx`$; $`D(\cdot\|dx)`$ is continuous and strictly convex there. So $`\nu^M`$ exists and is unique. It depends continuously on $`M`$.

**Full support.** If $`Z\ne\emptyset`$ is the set of the zeros of $`\nu^M`$, the value at $`(1-\varepsilon)\nu^M+\varepsilon\,dx`$ changes by $`|Z|\frac{\varepsilon}{|G|}\log\frac1\varepsilon+O(\varepsilon)`$. The gain is larger than the error for small $`\varepsilon`$. Right. The property is needed: Theorem 1 supposes it, and so does the division by $`g`$ in Lemma 5.

**(a), (b), (c).** (a) is the inequality for a supremum of affine functions; $`|H_{M'}-H_M|\le|M'-M|_1`$ gives the Lipschitz bound. (b) $`\int H_Md\nu-D(\nu\|dx)=\log Z_M-D(\nu\|\nu_M)`$ holds for every $`\nu`$; $`V\ge0`$ gives $`D_M\le\log Z_M\le|M|_1`$. (c) needs $`D\ge0`$ and $`\nu^M\in P_\delta(G)`$ only.

**Lemma 5.** $`T_M=-T_M`$, since $`\nu^M`$ is real. So $`\Pi_M`$ commutes with conjugation, $`f=H_\xi-\Pi_MH_\xi`$ is real, and it depends on $`\xi`$ linearly over $`ℝ`$. $`\nu_\xi=(1+f)\nu`$ has the total mass $`1`$ ($`0\in T_M`$), the same coefficients at the active characters, and at the finitely many other characters the coefficients stay below $`\delta`$ in modulus for small $`\xi`$; here it is used that $`\Gamma`$ is finite. $`(1+s)\log(1+s)\le s+\frac12s^2+|s|^3`$ for $`|s|\le\frac12`$ is right. *Why $`\ell`$ vanishes:* the maximality of $`\nu`$ gives $`\ell(\xi)\le C|\xi|_1^2`$ for all small $`\xi`$; for $`\tau\xi`$, $`\tau\downarrow0`$, this gives $`\ell(\xi)\le0`$, and the same for $`-\xi`$; so $`\ell=0`$. This is the place where the Lagrange multipliers of the usual proof are avoided. The last equality $`\int H_\xi f\,d\nu=\|f\|^2`$ is right, because $`f`$ and $`\Pi_MH_\xi`$ are real.

**(4.2), (4.3).** Right; the normalisation is that of (0.2) and (0.3): real and imaginary parts with variance $`1`$, so $`𝔼 H_{M(t)}(x)^2=\kappa^2t|A|/K=\kappa^2td`$.

**Lemma 6.** $`M(t+h)-M(t)`$ is independent of $`M(t)`$ and has the mean $`0`$; this makes the subtraction of $`\int H_\xi d\nu^M`$ possible, and (a) gives $`q_h\ge0`$. On $`\{|\xi|_1\le r_M\}`$ Lemma 5 is used; the rest of the expectation of the square is at most $`r_M^{-2}𝔼|\xi|_1^4=O(h^2)`$, and the cubic term is $`O(h^{3/2})`$. With $`|A|/K=d`$ one gets $`\liminf q_h(M)\ge\frac12\kappa^2d(1-\omega(M))`$ for every $`M`$. *Fatou:* $`q_h\ge0`$ is continuous, and for every sequence $`h_j\downarrow0`$ the lemma of Fatou gives the bound for $`\liminf_j`$; so it holds for $`\liminf_{h\downarrow0}`$. *The role of $`\Phi`$:* the inequality $`\omega\le\Phi`$ is used at every $`M`$, with one function $`\Phi`$ for the fixed $`t`$. So $`\Phi=\Phi_c`$ with $`c=c(t)`$ is allowed; $`c`$ may not depend on $`M`$. The note says exactly this. (If $`𝔼\Phi>1`$, the inequality is still right, because one only needs $`1-\omega\ge1-\Phi`$ and $`𝔼\Phi<\infty`$.)

**Lemma 7.** Theorem 1 is applied to $`\nu=\nu^M`$ (full support), $`T=\mathrm{Act}(M)`$ (possibly empty; then $`k=1`$) and $`c`$; the span of $`T\cup\{0\}`$ is $`\mathrm{span}(T_M)`$. The marginals of $`\nu_2=k\,\nu^M\otimes\nu^M`$ are $`\nu^M`$, and not $`\nu_M`$; this is what the formula $`D(\nu_2\|\nu_M\otimes\nu_M)=\iint k\log k\,d\nu^Md\nu^M+2D(\nu^M\|\nu_M)`$ needs. The double integrals are real, because $`k`$ is symmetric. $`\frac1{|A|}\sum_a\mathrm{Re}(\overline{a(x)}a(x'))=X(x-x')/d`$. Then (0.1) with $`2\kappa^2X(x-x')`$ and division by $`2\kappa^2d`$: the factor is right.

**Lemma 8, elements of order 2.** $`\int e^fm\,dz`$ with $`\hat m=|\hat\mu|^2`$: right. In the expansion of $`\prod_i(1+\tanh(2\theta)\mathrm{Re}\,\chi_i)`$ each factor contributes $`0`$, $`\chi_i`$ or $`-\chi_i`$; so exactly the sums $`\sum n_i\chi_i`$ with $`n_i\in\{-1,0,1\}`$ occur, and quasi-independence says that such a sum is $`0`$ only if all $`n_i`$ are $`0`$. If $`2\chi_i=0`$, the characters $`\chi_i`$ and $`-\chi_i`$ are equal, but the summand is still a nontrivial character. So elements of order 2 do no harm. $`\mathrm{Re}\,\chi`$ takes values in $`[-1,1]`$, $`\cosh s\le e^{s^2/2}`$, and $`\theta\delta^2-\theta^2=\delta^4/4`$ for $`\theta=\delta^2/2`$: right.

**(4.6).** *Second expectation:* half of the variance is $`\kappa^2td+\kappa^2tX(x-x')`$, and $`-2𝔼\log Z_M\le-\kappa^2td+2yd`$. Right. *First expectation:* the six differences are $`z,z,w,w,z+w,z-w`$; half of the variance is $`2\kappa^2td+\kappa^2t(2X(z)+2X(w)+X(z+w)+X(z-w))`$. With $`f=e^{2\kappa^2tX}`$ the inequality of Cauchy and Schwarz gives the geometric mean of $`\iint f(z)f(w)f(z+w)`$ and $`\iint f(z)f(w)f(z-w)`$; both are at most $`\|f\|_{3/2}^3`$ (Young, $`\frac23+\frac23+\frac23=2`$; $`f`$ is even). $`\|f\|_{3/2}^3=e^{2F(3\kappa^2t)}`$, and $`-4𝔼\log Z_M\le-2\kappa^2td+4yd`$. Right. $`F`$ is nondecreasing on $`[0,\infty)`$ because $`\int X=0`$.

**(4.7) and the end.** $`\frac12\cdot2\beta+\frac12\cdot4y=\beta+2y`$ and $`2𝔼 D_M\le2yd`$; so both brackets are at most $`(4y+\beta)d`$, and $`\frac12\kappa^2\cdot\frac1{2\kappa^2}=\frac14`$. Right. $`\Phi_c`$ is continuous, nonnegative and of finite mean, as the note says. *Comparison argument:* $`c=z(t)`$ is a number in $`(0,1)`$ for every fixed $`t<1`$; this uses $`\beta>0`$, which follows from strict convexity ($`X`$ is not constant), and $`z(t)\le\frac12\kappa^2t+\beta<1`$. $`\frac12\kappa^2z\le\frac12z`$ and $`\frac14(4y+\beta)\le z`$ give $`D^+z\le(\frac32+4\delta^{-4}C_1\log\frac2z)z`$, and $`\frac32\le3\log\frac2z`$ since $`\log\frac2z\ge\log2>\frac12`$; so $`C_2=3+4\delta^{-4}C_1`$. The lower right derivative of $`\log\frac2z`$ is $`-D^+z/z\ge-C_2\log\frac2z`$, so that of $`e^{C_2t}\log\frac2z`$ is nonnegative. A continuous function on $`[0,1]`$ with a nonnegative lower right derivative at every point of $`[0,1)`$ is nondecreasing. Right; the direction of the inequalities and the kind of the derivative (upper for $`z`$, lower for the logarithm) fit together. $`\beta_0=2(\kappa^2/8)^{\exp(C_2)}`$ gives $`z(1)\le\kappa^2/4`$; $`\beta_0\le\frac12`$; it depends on $`\kappa`$ and $`\delta`$ only. $`𝔼\|p_{M(1)}\|_\infty\le\kappa d`$ is (0.2), because $`M(1)`$ has the distribution of $`\kappa K^{-1/2}(g_a)_{a\in A}`$ and $`K^{-1/2}(|A|d)^{1/2}=d`$.

*The constants* are chosen in the right order: $`C_1`$ is absolute, then $`C_2(\delta)`$, then $`\beta_0(\kappa,\delta)`$; $`c`$ is chosen for each $`t`$; $`r_M`$ and $`C_M`$ may depend on everything, but they disappear in the limit $`h\to0`$ before the expectation is taken.

**"What is different from [SF]"**: (1) to (4) are right (compared with Section 4.3 of [SF]); credit in (2): F5.

**A second derivation of Lemma 6 and of the last step** is in Section 7.

## 4. Section 5 line by line

*Reduction to $`\langle A\rangle`$.* $`\pi`$ is surjective, because characters of a subgroup of a discrete group can be extended. The lifted measure $`\nu`$ is a probability measure with $`\hat\nu=0`$ outside of $`\Gamma'`$. So $`N_\delta(A)`$ in $`G`$ is at least $`N_\delta(A)`$ in $`G'`$; only this direction is used. The quotation of [FF], Section 0, for the equality is right.

*Finite subgroups.* $`\chi=(l,h)`$ is trivial on $`G_n`$ if and only if $`l\in nℤ^r`$ and $`h=0`$. (5.1) follows; for a trigonometric polynomial both sides are even equal from some $`n`$ on. $`n_0`$ exists, because $`A`$ and the set of the differences are finite; $`|A_n|=|A|`$, so that $`K`$ and $`d`$ do not change.

*Application of Theorem 2.* The group $`G_n`$ is finite, $`0\notin A_n`$, (0.2) holds with the same $`d`$ (the Gaussian coefficients are the same, and the maximum is taken over a smaller set), and $`F_n(3\kappa^2)\to F(3\kappa^2)\le\frac12\beta_0d<\beta_0d`$, because $`d\ge1`$. *The factor $`\frac12`$ is needed only here;* one could replace it by any number smaller than $`1`$.

*The limit.* $`|c^{(n)}_a|\le1`$ by orthogonality in $`L^2(m_n)`$. $`G=𝕋^r\times\widehat H`$ is metrisable, so sequences are enough for the weak\* compactness. $`\|p\|_\infty\le1`$, because every $`x\in G`$ is a limit of points $`x_n\in G_n`$ (one for each $`n`$) and $`p_n\to p`$ uniformly. $`\nu\in P_\delta(G)`$: for each $`\chi\ne0`$ the condition $`|\hat\nu_n(\chi)|\le\delta`$ holds from $`n(\chi)`$ on. $`\int p_n\,d\nu_n\to\int p\,d\nu`$, because $`p_n\to p`$ uniformly and $`\nu_n\to\nu`$ in the weak\* topology. So Theorem 3 is right. A second proof without compactness is in Section 7.

**Comparison with (I) of [W], word for word.** (I) is quoted as it stands in the published [W], end of Section 2; (0.1) there is (0.2) here. Order of the quantifiers: first the absolute constants $`c_0=\frac14`$, $`C_0=3`$; then, for given $`\kappa,\delta\in(0,1)`$, the number $`\beta=\frac12\beta_0(\kappa,\delta)\in(0,1)`$ and $`K_0`$ (every number is admissible, for example $`K_0=1`$); then all groups and all $`A`$. This is what Theorem 3 gives. $`\kappa=1`$ is allowed in Theorem 3 and not needed in (I). So the statement "(I) is true" is proved. (For $`\kappa`$ close to $`1`$ and large $`d`$ the hypothesis cannot hold, see W5 in `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`; this is no error, and the note claims nothing else.) The sentence that (I) was known for connected groups is right; [W] says so, too. For groups of exponent $`N`$ the statement was known from [BE], with a number $`\beta`$ that depends on $`N`$; [W] says this after (I).

## 5. Sections 5.2 and 6: is every sentence right and not too strong?

* *Corollary 5 of [TR]* is quoted correctly: the three equivalent statements are (P) for all discrete abelian groups, (P) for $`\bigoplus_{N\ge1}ℤ/N`$, and $`\sup_NS_0(N,c)<\infty`$ for all admissible $`c`$. It is right that this is a statement on the whole question and does not transfer the first part alone.
* *The second bullet* is right: Theorem 1 (b) of [TR] contains the inequality $`N_\delta(\varphi(F))\le\|\rho\|^2N_\delta(F)`$, and for one single set the measure $`\rho`$ in the proof of Theorem 3 (a) there has a norm which tends to $`1`$ for $`R\to\infty`$. So $`\varepsilon_R=\|\rho\|^2-1\to0`$.
* *The conditional statement* "if (II) holds for all finite abelian groups, with constants which do not depend on the group, then (P) holds for all discrete abelian groups" is **right**. I checked the argument step by step. Let $`\Lambda\subset\bigoplus_Nℤ/N`$ satisfy $`A(\Lambda)=B_0(\Lambda)`$. The deduction in [W], Section 3, uses (I) and (II) only for finite sets $`A\subset\Lambda`$. The group $`\langle A\rangle`$ is finite. $`N_\delta(A)`$ (by the reduction in Section 5.1; here the inequality "at least" is enough), (0.2), $`F`$, $`d(B)`$ for $`B\subset A`$, and so the hypotheses and the conclusions of (I) and (II), can be formed in the dual group of $`\langle A\rangle`$. Theorem 2 takes the place of (I), with $`C_0=3`$; $`\kappa`$ is chosen with $`3\kappa^2\le s_0`$. So every such $`\Lambda`$ is a Sidon set, that is, (P) holds for $`\bigoplus_Nℤ/N`$, and Corollary 5 of [TR] gives (P) for all groups. The constants in (II) are $`s_0`$ (absolute), $`c_3(\beta)`$, $`K_1(\beta,\delta)`$; the words "do not depend on the group" are needed and are there. The statement is conditional, and the note says so.
* *"What does not follow"*, and *Section 6*: right. (II) is quoted word for word as in the published [W] (the assumptions "at the beginning of this section" are written out). The words in bold type are not too strong and not too weak. "Theorem 3 gives no new example of a group or of a set $`\Lambda`$ for which the answer is known" is right.
* *Dependence of the results*: right. Section 2 does not use the two quoted results; Theorems 1, 2, 3 do.
* The sentence in the introduction "because only then a certain reproducing kernel can always be made constant on the diagonal by a weight" is right in both directions. If $`G`$ is not connected, $`\Gamma`$ has a subgroup $`V`$ of prime order $`p`$. For $`S=V`$ the functions in $`w\,\mathrm{span}(V)`$ are $`w`$ times functions which are constant on the $`p`$ cosets of $`V^\perp`$, and the diagonal of the kernel is $`p`$ only if all cosets have the mass $`\frac1p`$. For connected $`G`$ and $`\nu`$ with a density the weight exists ([SF], proof of Lemma 4).

## 6. Attempts to break Theorem 1

**6.1. Lower bounds for the entropy.** Let $`k`$ satisfy the first two conditions in (1.1), and (1.2) for the functions $`a=\chi\in T`$. As $`\|\Pi\chi\|=1`$,

```math
\iint k(x,y)\,\mathrm{Re}\bigl(\overline{\chi(x)}\chi(y)\bigr)\,d\nu(x)\,d\nu(y)\ge1-c\qquad(\chi\in T).\qquad(6.1)
```

*(i) $`\nu=dx`$, $`T`$ quasi-independent with $`n`$ elements.* For $`\lambda\ge0`$ let $`f=\lambda\sum_{\chi\in T}\mathrm{Re}\,\chi`$. By (0.1), (6.1) and the computation in the proof of Lemma 8,

```math
\iint k\log k\,dx\,dy\ \ge\ \lambda(1-c)\,n-\log\int e^f\,dz\ \ge\ n\bigl(\lambda(1-c)-\log\cosh\lambda\bigr),
```

and the best $`\lambda`$ gives $`n\,(\log2-h(\frac c2))`$ with $`h(p)=-p\log p-(1-p)\log(1-p)`$. For $`c\le\frac12`$ this is at least $`0.13\,n`$. *So the factor $`q(T)`$ in (1.1) is necessary, for every quasi-independent $`T`$ in every finite group.*

*(ii) $`\nu=dx`$, $`T`$ a basis of $`(ℤ/m)^n`$, $`m`$ large.* Then $`\int e^f\,dz=I^n`$ with $`I\to I_0(\lambda)`$ for $`m\to\infty`$, and $`\log I_0(\lambda)=\lambda-\frac12\log(2\pi\lambda)+o(1)`$ for $`\lambda\to\infty`$. With $`\lambda=\frac1{2c}`$ the entropy is at least $`n(\frac12\log\frac1c-C)`$ for $`m\ge m_0(c)`$, with an absolute constant $`C`$. *So the factor $`\log\frac2c`$ is necessary, too*, up to the constant. In $`(ℤ/2)^N`$ we have $`|\langle T\rangle|=2^{q(T)}`$, and the kernel of the subgroup $`\langle T\rangle`$ has an entropy of at most $`q(T)\log2`$ for all $`\nu`$ and $`c`$; so there this factor is not needed. This is no contradiction.

*(iii) $`\nu`$ near a subgroup, and $`\nu`$ with a very large atom.* Let $`G=(ℤ/2)^N`$, let $`H`$ be a subgroup of index $`2^n`$, $`m_H`$ its uniform measure, $`V=H^\perp\cong(ℤ/2)^n`$, $`T`$ a basis of $`V`$, and $`\nu=(1-\varepsilon)m_H+\varepsilon\,dx`$. (For $`H=\{0\}`$ this is an atom of mass about $`1-\varepsilon`$.) If $`4\varepsilon\le c`$, then $`k=1`$ is good enough: $`\|\Pi a\|^2-|\int a\,d\nu|^2`$ is the variance of $`\Pi a`$ with respect to $`\nu`$; it is at most the variance of the function which on each coset of $`H`$ is equal to the $`\nu`$-mean of $`a`$ there, and this is at most $`4\nu(G\setminus H)\le4\varepsilon`$. If $`c<\varepsilon`$, apply (0.1) for every $`x`$ to the measure $`k(x,\cdot)\nu`$ and the function $`y\mapsto\lambda\sum_{\chi\in T}\chi(x)\chi(y)`$, and integrate over $`x`$; with $`\sigma(x)=\sum_{\chi\in T}\chi(x)`$

```math
\iint k\log k\,d\nu\,d\nu\ge\lambda(1-c)n-\int\log\bigl((1-\varepsilon)e^{\lambda\sigma(x)}+\varepsilon\cosh^n\lambda\bigr)d\nu(x)\ge\varepsilon n\Bigl(\lambda\bigl(1-\tfrac c\varepsilon\bigr)-\log\cosh\lambda\Bigr)-\varepsilon\lambda\sqrt n ,
```

because the logarithm is at most $`\lambda n`$ for $`x\in H`$ (this is used for the part $`(1-\varepsilon)m_H`$ of $`\nu`$) and at most $`\lambda|\sigma(x)|+n\log\cosh\lambda`$ for all $`x`$ (this is used for the part $`\varepsilon\,dx`$), and $`\int|\sigma|dx\le\sqrt n`$. So the entropy is at least $`\varepsilon n(\log2-h(\frac c{2\varepsilon}))-C(\frac c\varepsilon)\,\varepsilon\sqrt n`$. This is compatible with (1.1); the kernel $`1/\nu([x])`$ of the subgroup $`V`$ (remark at the end of Section 2.4) has the entropy $`\varepsilon n\log2+O(1)`$.

*(iv) No suspicious consequence.* For $`\nu=dx`$ the weight $`w=1`$ is a maximiser, its kernels are translation invariant, and Theorem 1 says nothing more than Fact 2 in [SF] (Proposition 3 of [W]) with Theorem Q. For $`c\to0`$ the bound in (1.1) tends to $`\infty`$; the entropy needed is never more than $`\log|\langle T\rangle|`$ (kernel of the subgroup $`\langle T\rangle`$), also for a very bad $`\nu`$. So nothing contradicts known facts.

**6.2. Where a counterexample could hide.** The critical points in Sections 2 and 3 are: the maximiser exists only in the closure; the kernels of $`W'_n`$ and $`W_n`$ belong to *the same* weights $`w_n`$; $`\rho>0`$ (large atoms); the derivative in Lemma 3 is taken inside the closure. I checked each of them by hand (Lemma 2 (a), (c), (d) and (2.3)). For an atom with $`\nu(x_0)>1/|S'|`$ one has $`\rho(x_0)\le1/\nu(x_0)<|S'|`$, so $`\rho`$ is not constant; then (2.6) splits the space, and (2.8) still holds with $`k`$ supported on the pairs with $`\rho(x)=\rho(y)`$. In (iv) of the proof of Proposition 4 only $`r\ge0`$ and $`\int\log(1+r)d\nu\le\gamma`$ are used; both are right.

**6.3. Numerical attempts** (floating point, no proof; my own programs). `checks/first-part-in-all-groups-2/e1_structured.py`: the groups $`(ℤ/2)^n`$ ($`3\le n\le6`$), $`(ℤ/4)^2`$, $`(ℤ/4)^3`$, $`ℤ/16`$, $`ℤ/32`$, $`ℤ/64`$; $`\nu`$ with an atom of mass $`0.5`$, $`0.9`$, $`0.999`$, $`\nu`$ near a subgroup ($`0.99`$ and $`0.9999`$ of the mass), multiscale, random, a Riesz product, and uniform; $`T`$ a basis, a basis with two sums, elements of order $`2`$ and $`4`$, dyadic sets, one or two characters; $`S'=jT_0`$, $`S=(j+1)T_0`$. $`\Theta(S')`$ is computed exactly up to rounding: a construction gives a lower bound, and a certificate (Section 8) an upper bound; in all 486 cases they agree up to $`4\cdot10^{-15}`$. In 249 cases there is an atom $`>1/|S'|`$, in 269 cases $`\rho`$ has more than one value. (2.5), (2.6), (2.7) hold; (2.8) was tested in the stronger form with $`2\int\min(r,1)d\nu`$ in place of $`3\gamma`$ for 5760 functions $`a`$ which were found by an ascent: no violation, largest quotient of the two sides $`0.9974`$. `checks/first-part-in-all-groups-2/e3_uniform_entropy.py`: $`\nu`$ uniform on $`(ℤ/2)^n`$, $`n\le64`$, the kernel of Proposition 4 for $`S'=jT_0`$: its entropy is always at least the lower bound (i), with a quotient between $`1.17`$ and $`4.9`$.

These tests concern Proposition 4, and not the constants of Theorem 1. Since $`u\ge10^4\log2`$, in all groups of these tests some $`jT_0`$ with $`j<uq`$ is already the group $`\langle T\rangle`$, and Theorem 1 holds there with the kernel of this subgroup and $`\gamma=0`$. The same is true for the tests in Section 8 of the note, which claims nothing else.

## 7. Second derivations of critical steps

**7.1. Lemma 6 and (4.7) without Fatou and without one-sided derivatives.** Let $`u(t)=𝔼 V(M(t))`$, and regard $`V`$ as a function on $`ℝ^{2|A|}`$. It is a maximum of affine functions of $`M`$, so it is convex, and it is Lipschitz by (a). Its distributional Laplacian is a nonnegative measure. By Alexandrov's theorem $`V`$ has a second-order Taylor expansion with a Hessian $`D^2V(M)`$ at almost every $`M`$, and the trace of $`D^2V`$ is the density of the absolutely continuous part of that measure. $`M(t)`$ has the generator $`\frac{\kappa^2}{2K}\Delta`$ and for $`t>0`$ a smooth positive density. So for $`0<t_1<t_2\le1`$

```math
u(t_2)-u(t_1)\ge\int_{t_1}^{t_2}\frac{\kappa^2}{2K}\,𝔼\,\mathrm{tr}\,D^2V(M(t))\,dt .
```

At a point $`M`$ of this kind the gradient is $`\xi\mapsto\int H_\xi d\nu^M`$ by (a), and Lemma 5 gives $`D^2V(M)(\xi,\xi)\ge\|H_\xi-\Pi_MH_\xi\|^2`$. For the unit vectors in the directions of $`\mathrm{Re}\,M_a`$ and $`\mathrm{Im}\,M_a`$ we have $`H_\xi=\mathrm{Re}\,a`$ and $`H_\xi=-\mathrm{Im}\,a`$; so the trace is at least $`\sum_a\|a-\Pi_Ma\|^2=|A|(1-\omega(M))`$. ($`\omega`$ is a Borel function, because $`M\mapsto\nu^M`$ is continuous and the sets $`\{M:\chi\in\mathrm{Act}(M)\}`$ are closed.) As $`|A|/K=d`$,

```math
y(t_2)-y(t_1)\le\frac{\kappa^2}2\int_{t_1}^{t_2}𝔼\,\omega(M(t))\,dt .
```

$`y`$ is absolutely continuous, because $`|u(t_2)-u(t_1)|\le𝔼|M(1)|_1\,(\sqrt{t_2}-\sqrt{t_1})`$. (Use $`V(M(t))`$ in distribution: $`M(t)`$ has the distribution of $`\sqrt t\,M(1)`$.) With $`\omega\le\Phi_{z(t)}`$ one gets $`z'\le C_2z\log\frac2z`$ for almost all $`t`$. So the absolutely continuous function $`\log\log\frac2z`$ has a derivative $`\ge-C_2`$ almost everywhere, and $`\log\frac2{z(1)}\ge e^{-C_2}\log\frac2\beta`$, as in the note.

**7.2. The last step of Theorem 3 without compactness.** Let $`n`$ be large, $`R=\lfloor n/2\rfloor`$, and let $`\kappa_R`$ be the product of the measures with the density $`\sum_{|j|<R}(1-\frac{|j|}R)\zeta^j`$ on the $`r`$ factors $`𝕋`$ and of the unit mass at the neutral element of $`\widehat H`$. It is a probability measure, and $`\hat\kappa_R(l,h)=\prod_j(1-|l_j|/R)_+`$. As $`\hat\kappa_R=0`$ at $`(l,0)`$, $`l\in nℤ^r\setminus\{0\}`$, we have $`m_n*\kappa_R=dx`$. Let $`a=(l_a,h_a)`$ for $`a\in A`$, and let $`n`$ be so large that all coordinates of all $`l_a`$ are smaller than $`n/2`$ in modulus.

*Measures.* If $`\nu\in P_\delta(G_n)`$, then $`\nu'=\nu*\kappa_R\in P_\delta(G)`$: for $`\chi\ne0`$ either $`\chi`$ is not trivial on $`G_n`$, and $`|\hat\nu'(\chi)|\le|\hat\nu(\chi)|\le\delta`$, or $`\chi=(l,0)`$ with $`0\ne l\in nℤ^r`$, and $`\hat\kappa_R(\chi)=0`$. *Polynomials.* Let $`p=\sum_ac_aa`$ with $`|p|\le1`$ on $`G_n`$. The measure $`(p\,m_n)*\kappa_R`$ is dominated by $`m_n*\kappa_R=dx`$; comparing the coefficients one finds that its density is $`\tilde p=\sum_ac_a\hat\kappa_R(a)\,a`$. So $`\|\tilde p\|_\infty\le1`$. *Together:* $`\int\tilde p\,d\nu'=\sum_ac_a\hat\kappa_R(a)^2\int a\,d\nu`$, and $`|c_a|\le1`$, $`|\int a\,d\nu|\le\delta`$. Hence

```math
N_\delta(A)\ \ge\ N_\delta(A_n)-\delta\sum_{a\in A}\bigl(1-\hat\kappa_R(a)^2\bigr),
```

and the sum tends to $`0`$ for $`n\to\infty`$. With $`N_\delta(A_n)\ge\frac\kappa4`$ for all large $`n`$ this is Theorem 3. (It is the idea of [TR], Theorem 1 (b), in the form which is needed here.)

## 8. Section 7: is the attribution fair?

**Yes, with the additions F5, F6, F8, F9.** Nothing that is known is presented as new, and the claims under "What may be new" are modest and right as far as I can see.

*What I checked in the sources.*

* arXiv:2504.05687v1 (Jambulapati, Li, Tian): Propositions 1 and 2, and the attributions there, are quoted correctly. The consequence for the closure of the vectors $`\tau`$ is right. That $`\tau`$ of a weight lies in the polytope one also sees directly: $`\sum_{x\in X}\nu(x)𝒦_W(x,x)=\mathrm{tr}(1_XP_W)\le\mathrm{rank}(1_XP_W)=\dim\,\mathrm{span}(S)|_X`$.
* arXiv:0907.2820v1 (Berman, Boucksom, Witt Nyström), Section 2: the functional, its critical points, the attribution to Donaldson and the remark on balanced metrics are quoted correctly.
* M. B. Cohen, R. Peng, arXiv:1412.0588: Definition 2.2 and Lemma 4.1 are what the note says. "Formally the case $`p\to0`$" is right: with the density $`v=u^{1/2-1/p}`$ the condition of Lewis is $`𝒦_{v\,\mathrm{span}}(x,x)=n\,v(x)^{2p/(p-2)}`$, and the exponent tends to $`0`$.
* The bibliographic data of all twelve entries of the list that have a DOI agree with Crossref; the arXiv number of the thirteenth is right.
* *Comparison with the other notes.* [SF], Section 7, quotes Barthe and Forster with the same data, from arXiv:2005.04918v1, p. 3; it also quotes Tyler (F8). [Q] has no literature on this subject. My own earlier report on Theorem Q quotes only literature on dissociated sets and additive dimension. There is no contradiction.
* I did not read the papers of Barthe, Forster, Lieb, Bennett–Carbery–Christ–Tao, Gelfand–Goresky–MacPherson–Serganova, Kiefer–Wolfowitz, Donaldson, Lewis, Sinkhorn, Tyler, and Fujishige's paper of 1980. The note says openly which texts were read.

*What I searched* (general web search, the search of arXiv, Crossref; one day): lexicographically optimal base and minimisation of separable convex functions; leverage scores together with matroid base polytopes, sums of logarithms or relative entropy, and principal partitions; limits of matrix, operator and radial isotropic scalings if no scaling exists; the integral of the logarithm of the diagonal of a reproducing kernel or Christoffel function, maximised over weights; and work of 2025 and 2026 on the question of Pigno and Saeki and on projections onto spans of characters in $`L^2(\nu)`$. I found the papers in F9 and F10. I found neither the inequality (2.8) nor Theorems 1 to 3 nor the use of the functional $`\int\log𝒦_W(x,x)d\nu`$ for such a purpose. A search of this extent cannot exclude that they are known.

*The two statements which the author had not checked (F9).* Let $`r(X)`$ be the dimension of the space of the restrictions of $`\mathrm{span}(S')`$ to $`X\subset G`$, and $`B=\{\tau:\tau(X)\le r(X)\ (X\subset G),\ \tau(G)=r(G)\}`$ the base polytope. Let $`\tau^*`$ be the maximiser of $`\sum\nu\log(\tau/\nu)`$ on $`B`$, $`\rho=\tau^*/\nu`$, let $`\rho_1<\dots<\rho_k`$ be its values, $`X_i=\{\rho\le\rho_i\}`$ and $`D_i=X_i\setminus X_{i-1}`$.

*The sets $`X_i`$ are tight,* that is, $`\tau^*(X_i)=r(X_i)`$. If $`\tau^*+\varepsilon(1_x-1_y)\in B`$ for small $`\varepsilon>0`$, then maximality gives $`1/\rho(x)\le1/\rho(y)`$. So the smallest tight set which contains $`x`$ is contained in $`\{\rho\le\rho(x)\}`$, and $`X_i`$ is a union of tight sets, hence tight. *$`\tau^*`$ is optimal for all convex functions at the same time.* Let $`g`$ be convex on $`(0,\infty)`$ and $`\tau\in B`$ positive. As $`\tau(X_i)\le r(X_i)=\tau^*(X_i)`$ for $`i<k`$, with equality for $`i=k`$,

```math
\sum_x\nu\,g\Bigl(\frac\tau\nu\Bigr)-\sum_x\nu\,g\Bigl(\frac{\tau^*}\nu\Bigr)\ge\sum_xg'(\rho)(\tau-\tau^*)=-\sum_{i< k}\bigl(g'(\rho_{i+1})-g'(\rho_i)\bigr)(\tau-\tau^*)(X_i)\ge0 .
```

For $`g(s)=s^2`$ the minimiser is the lexicographically optimal base with respect to $`\nu`$ (Fujishige; Theorem 19 of his survey); so $`\tau^*`$ is this base. *Principal partition.* For $`\rho_i\le\lambda\le\rho_{i+1}`$ and every $`X`$ we have $`r(X)-\lambda\nu(X)\ge\tau^*(X)-\lambda\nu(X)\ge\tau^*(X_i)-\lambda\nu(X_i)=r(X_i)-\lambda\nu(X_i)`$. So the $`X_i`$ are minimisers of $`r-\lambda\nu`$, and the $`D_i`$ are unions of pieces of the principal partition.

*A certificate for the value (used in `e1_structured.py`).* Let $`\emptyset=X_0\subset X_1\subset\dots\subset X_k=G`$ be any chain for which the numbers $`\rho_i=(r(X_i)-r(X_{i-1}))/\nu(D_i)`$ are positive and nondecreasing, and $`\rho=\rho_i`$ on $`D_i`$. For positive $`\tau\in B`$, by $`\log s\le s-1`$ and summation by parts, $`\sum\nu\log\frac\tau\nu\le\sum\nu\log\rho+\sum\frac\tau\rho-1\le\sum\nu\log\rho+\sum_i\frac{r(X_i)-r(X_{i-1})}{\rho_i}-1=\sum\nu\log\rho`$. So $`\Theta(S')\le\sum_i\nu(D_i)\log\rho_i`$.

## 9. Section 8 of the note

I ran the two programs of the author again. The first one gives the output that was delivered with the note: 160 cases, 103 with an atom larger than $`1/|S'|`$, 960 functions, no violation, largest quotient $`0.9811`$ in 546 cases. The other one: 200 cases, no violation. The description in Section 8 is right, and it says clearly that these computations are no part of the proofs. `checks/first-part-in-all-groups-2/e2_lemma5.py` is my own test of Lemma 5, (4.1) and (4.5) with computed maximisers $`\nu^M`$ in 72 cases (8 groups of order at most 16; duality gap at most $`1.2\cdot10^{-9}`$; 66 cases with active characters, 38 with an active character of order 2): (4.1) holds up to $`4\cdot10^{-15}`$; for $`|\xi|_1=0.2,\,0.1,\,0.05,\,0.025`$ the left side in Lemma 5 minus the first three terms on the right is never smaller than $`-0.14\,|\xi|_1^3`$; (4.5) holds with a large margin (largest quotient of the two sides $`0.16`$).

## 10. The pointers in the older notes

The texts were given in a separate file: ten short changes (A1 to A10) in [W], [Q], [SF] and `NOTE-BOUNDED-EXPONENT.md`, each with the old and the new text; every old text occurs exactly once in the public file, also after the changes before it. The places A1, A4, A6 say something that is no longer true; A7 lists the case of groups with torsion as open. Seven optional changes (B1 to B7) concern [TR], the paper and the sheet of the problem, where the sentences are true but no longer complete.

## 11. Limits of this report

I did not audit Theorem Q and Proposition C (a) again. Sections 0, 2 and 3 were read, but the first auditor is responsible for them. The computations are evidence and no proof. In the literature I could only check what is openly available. I did not try to improve constants.
