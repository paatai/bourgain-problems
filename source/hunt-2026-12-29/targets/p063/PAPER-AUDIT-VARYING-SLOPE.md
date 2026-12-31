*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, about the paper `papers/p063-compactness-bilinear-averages-curves.tex` in the version before the corrections. The agent had no part in writing the paper. Its corrections F1 to F6, F8 and F9 are made in the published version, so the line numbers below belong to the older file. The programs are in `checks/paper-a-audit`. No human has checked the paper or this report. sha256 of the original report: 69c3582dfaa12e0c03507509384a13c9697be3c322d025c8879da36e5824c78c.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of "Compactness of bilinear averages along C¹ curves: a second proof of a theorem of Z. Wang"

30 December 2026. Object: `p063-compactness-bilinear-averages-curves.tex` (sha256 `4a0276a4cb295f6efffce9b1700ad6da1c1e7e3a743c1dc9711e90b3d62df255`, as expected) and the `.pdf` of 20 pages. Line numbers are those of the `.tex`; numbers of statements and equations are those of the `.pdf`.

What I did: three complete passes line by line with every display recomputed by hand, the first one before I opened the earlier note and its audit, and a fourth reading while I wrote this report. All cited sources that are open were read at the cited places. Some formulas were tested by computer. I am an AI agent. This is not a formal verification, and no human has checked the paper or this report.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** I found no error in the mathematics and no gap. All fixes concern credit, sources and wording. F1, F2 and F3 should be done before the paper is made public; F4, F5 and F6 are quick corrections; F7 to F11 are optional.

| Statement | Lines | Verdict |
|---|---|---|
| Theorem 1 | 106-118, proof 177-207, 235-280, 286-735 | VALID |
| Remark 2 (norm of L¹(Q)) | 122-124, proof 282-284 | VALID |
| Lemma 3 (one frequency scale) | 296-325 | VALID |
| Lemma 4 (bounded functions) | 360-412 | VALID |
| Lemma 5 (averaging formula) | 444-504 | VALID |
| Lemma 6 (limit measures) | 583-602 | VALID |
| Lemma 7 (measurable choice of the atoms) | 608-616 | VALID |
| Lemma 8 (functional equation) | 618-659 | VALID |
| Proposition 9 (one pair of functions) | 661-698 | VALID |
| Proposition 10 (example) | 743-784 | VALID |

Parts without a number:

| Part | Lines | Verdict |
|---|---|---|
| (iv) ⇒ (i), (iv) ⇒ (ii) | 193-207 | VALID |
| (i) ⇒ (iv) without (H) | 211-233 | VALID |
| (i) ⇒ (iii), (ii) ⇒ (iii) | 235-280 | VALID |
| (K) = compactness of Bourgain's map on the projective tensor product | 83 | VALID (credit: F5) |
| Examples (a), (b), (c) | 127-131 | VALID |
| Section 9 (cutting of the weight, a = a') | 700-735 | VALID |
| Section 10.1 (role of (H)) | 740-741 | VALID |
| Section 10.2 (less regular maps, locally Lipschitz maps) | 786-787 | VALID |
| Comparison with the literature | 133-157 | accurate, not complete: F1, F2, F6 |
| Provenance | 789-792 | must be updated: F3 |

## 2. Findings

No finding concerns the correctness of a proof. I applied F1 to F6, F8 and F9 to a private copy of the paper. It compiles without warnings (21 pages). The changes are in `suggested_changes.diff`.

### F1. The comparison with Wang omits that the last step is nearly the same (lines 138 and 142). *Minor, credit; should be fixed.*

The paper lists as common to both texts the choice of the two pairs, the cutting of the weight and the comparison of derivatives. It presents the functional equation as a difference ("a functional equation for functions that are only measurable"). But Wang's Lemma 3.1 is the same kind of statement as Lemma 8. It says: if $`F`$ is continuous and $`F(x+t)-F(x)=F(y+t)-F(y)`$ for a set of positive measure of triples $`(x,y,t)`$ with $`x,x+t,y,y+t\in S`$, then $`F`$ is affine on a subset of $`S`$ of positive measure. Its proof has the same steps: density point, additive function of the increment, continuity, Fubini. The functions are the same as well: Wang's $`F`$ is $`\log|\alpha'/(1-\alpha')|`$ as a function of $`y`$ and, for the other choice of variables, $`\log|\alpha'|`$ as a function of $`y-\alpha(y)`$. These are $`\Phi=\log|\kappa_i/\kappa_j|`$ for the pairs (2,3) and (2,1); compare (3.2) and (3.4) in [Wa26] with (8.3) and (8.4).

For continuous Φ, the only case used in Proposition 9, Lemma 8 even follows from Wang's Lemma 3.1 (derivation C in Section 5). So the real difference of method is the way from "no decay" to the additive relation: phase space, one Cauchy-Schwarz inequality and limit measures here, a fourfold integral and its Jacobian there.

Text to insert in line 142 before "Wang's proof is shorter.":

```latex
From this point on the two proofs are close to each other. Both need the fact that a function $\Phi$
which satisfies an additive relation on a set of positive measure is affine on a set of positive
measure, and $\Phi$ is the same function in both proofs, namely $\log|\alpha'/(1-\alpha')|$ as a
function of $y$ and $\log|\alpha'|$ as a function of $y-\alpha(y)$. For continuous $\Phi$, which is the
case that we need, our Lemma~\ref{lem:cauchy} follows from \cite[Lemma~3.1]{Wa26}: if the set $E$ in
Lemma~\ref{lem:cauchy} has positive measure, then by the Cauchy--Schwarz inequality the set of all
$(p,p',q,q')$ with $(p,q),(p',q),(p,q'),(p',q')\in E$ has positive measure, and for these points
$\Phi(z+t)-\Phi(z)=\Phi(z'+t)-\Phi(z')$ with $z=p'-q$, $z'=p'-q'$, $t=p-p'$.
```

### F2. Joly-Métivier-Rauch: more was known than the paper says (lines 148 and 155). *Minor, credit and precision; should be fixed.*

(a) Line 155: "So for real-analytic $`\alpha`$ and smooth weights the equivalence of (i) and (iii) was known in substance." The condition "not affine" is missing in this sentence. For $`\alpha(y)=2y`$ property (iii) is true and (i) fails.

(b) For real-analytic $`\alpha`$ that is not affine, the equivalence of (i), (ii) and (iii) already follows from the announcement of 1993/94, not only from Christ-Zhou. For smooth $`\alpha`$, Théorème 4.1 there gives (i) and (ii) whenever $`\alpha'\notin\{0,1\}`$ and $`\kappa'\ne0`$ almost everywhere on $`U`$. Section 2 of the problem sheet P063 states this as an unaudited remark for the compactness property. I checked it: by (2.2) the weight can be replaced by a smooth one supported where $`\alpha'\notin\{0,1\}`$ and $`\kappa'\neq0`$. If $`f_n\to f`$, $`g_n\to g`$ weakly, test with $`h_n=1_Q\overline{(T_w(f_n,g_n)-T_w(f,g))}`$, which tends to 0 weakly; Théorème 4.1 gives $`\|T_w(f_n,g_n)-T_w(f,g)\|_{L^2(Q)}\to0`$, and this implies (K) and (D). So, compared with the older literature, Theorem 1 is new only for maps whose curvature vanishes on a set of positive measure or is not defined; line 153 says this at the end, but lines 148 and 155 do not.

Text for line 148, after "up to a factor without zeros.":

```latex
By \eqref{eq:dual} a null set of $y$ does not matter for our averages. So, with smooth cut-offs,
Th\'eor\`eme~4.1 gives (i) and (ii) for every smooth $\alpha$ such that $\alpha'\notin\{0,1\}$ and
$\kappa'\ne0$ almost everywhere on $U$; for (ii) this is also noted in \cite[Section~2]{P063}.
```

Text for line 155, in place of the sentence quoted in (a):

```latex
So for smooth weights and real-analytic $\alpha$ that is not affine the equivalence of (i) and (iii)
was known in substance. In fact, for such $\alpha$ the equivalence of (i), (ii) and (iii) already
follows from \cite{JMR94}, see also \cite[Section~2]{P063}. Either the zeros of $\kappa'$ on
$\{\alpha'\notin\{0,1\}\}$ are isolated, and Th\'eor\`eme~4.1 applies as described above. Or $\kappa$
is equal to a constant $-c\ne0$, that is, $\alpha''=c\,\alpha'(1-\alpha')$; then integration gives the
relation in (iii), and this is a resonance.
```

### F3. Provenance is out of date and not exact (lines 790-792). *Minor; must be updated.*

- "The present paper itself was not audited" is no longer true.
- "It added Remark 2 ... and the direct proof of (i) ⇒ (iv)": the content of Remark 2 with its proof is finding F4 of the audit of the source text (`AUDIT-VARYING-SLOPE.md` in this folder). Section 6 of that audit also sketches how (iv) follows from (i) and (ii) by localization with smooth cut-offs.
- I cannot verify the sentences about who read what.

Text to add after the sentence "It added ...":

```latex
The content of Remark~\ref{rem:L1}, with its proof, and a sketch of a proof that (iv) follows from
(i) and (ii) are also in the audit that is described next.
```

Text in place of "The present paper itself was not audited." (and delete the comment in line 791):

```latex
After that, one more AI agent audited the present paper line by line. It found no error in the
mathematics, and it proved Lemmas~\ref{lem:limit} and~\ref{lem:cauchy} a second time in a different
way. Its remarks on credit, sources and wording are taken into account in this version.
```

### F4. Bourgain's preprint is openly readable (lines 77, 85, 796). *Minor, source.*

The public PDF of IHES/M/87/3 (title page: February 1987; 15 PDF pages) is at `https://archives.ihes.fr/files/original/c8f21f2cb4cb7121c0dbea9683373117.pdf`. I compared:

- The quotation in lines 70-76 agrees word for word with item (2) on printed page 14.
- Item (1) there says that $`T_1:L^2\hat\otimes L^2\to L^2[0,1]`$ "is a compact operator"; the tensor symbol has no subscript. The paper reports this correctly. "The paper ends with two remarks" is correct.
- Bourgain's estimate is Lemma 5, inequality (2.4) (printed pages 3-4): $`\tau`$ is a smooth bump function supported by $`[0,1]`$, supp $`\hat f\subset[N,2N]`$, and $`\|\int f(x+y^2)g(x+\frac yR)\tau(y)dy\|_{L^1[0,1]}\le C_\tau N^{-\delta}\|f\|_2\|g\|_2`$ with an absolute $`\delta>0`$. So the claim in Remark 2 that L¹ is the norm in Bourgain's estimate is right. The version in line 85, with support in $`[\frac12,2]`$, follows by the substitution $`y=2y'`$ (with $`R=2`$).

So "We have not seen [B88] itself" can be replaced:

```latex
We quote from the preprint version IHES/M/87/3 of \cite{B88}, printed page~14.
We have not seen the journal version.
```

In line 85 cite "Lemma 5 in the preprint of [B88], where the support is in [0,1]" together with [DGR19]. In line 796 add the preprint, its date and the link. (Wang's Section 1.1, which line 77 cites for item (1), does not contain the map under the name $`T_1`$.) The journal version is not open; I have not read it.

### F5. The projective tensor product is already in Wang's paper (line 83). *Tiny, credit.*

The statement and the argument with the closed absolutely convex hull are also in Section 1.1 of [Wa26], and Section 2.1 there shows that the question changes for the Hilbert tensor product. Text to insert after "is compact.":

```latex
This is also said in \cite[Section~1.1]{Wa26}. For the Hilbert tensor product the map would not be
compact even for $\alpha(y)=y^2$, see \cite[Section~2.1]{Wa26}.
```

### F6. "for polynomials" is too broad (line 157). *Tiny, precision.*

Lemma 1.4 of [DGR19] is for monic polynomials of degree greater than 1 without constant term, and for the scales $`(j,\ell)`$ in a product of two "admissible" sets, which contain many scales but not all. Text:

```latex
are proved by Durcik, Guo and Roos for monic polynomials of degree at least two without constant
term, at many dyadic scales \cite[Lemma~1.4]{DGR19}
```

### F7. Lemma 8 can be shortened (lines 644-656). *Optional.*

In the application $`\Phi=\log|\rho|`$ is continuous. By (8.2), $`|\ell(s)-\ell(s')|\le\sup_{z\in B_0}|\Phi(z+s)-\Phi(z+s')|`$, so ℓ is continuous at once. The paragraph on measurability and Steinhaus's theorem are then not needed. For measurable Φ see derivation B. The present proof is correct.

### F8. Measurability of the set E<sub>0</sub> (line 683). *Optional, one sentence.*

The left side of (8.5) is a measurable function of $`(p,q)`$ by Fubini's theorem, because $`p\mapsto\mu^i_p`$ and $`q\mapsto\mu^j_q`$ are measurable. The paper uses this without saying it.

### F9. Order of the limits (line 508). *Optional, one sentence.*

A reader of Section 7 is helped by: "The order of the limits will be: first $`n\to\infty`$ for a fixed number $`\eta>0`$ and a fixed continuous approximation of the weight, then the approximation tends to the weight, and at the end $`\eta\to0`$." One may add that the values of $`\kappa_i^*`$ outside $`\gamma(I)`$ are used only to make the integrand with $`\widetilde W`$ continuous; in the statements they play no role, since $`W=0`$ there.

### F10. Wording (lines 53, 104, 790). *Style.*

"generated using Grok Bot using Grok Build" has "using" twice; leave it if the formula is prescribed. That the proof was found "from the statement alone" is said three times (abstract, line 104, Provenance). A reader cannot verify it; once is enough.

### F11. Two optional references.

Christ-Durcik-Roos (arXiv:2008.10140v2, Sections 1.3 and 3.1) also localize and then "eliminate one of the three functions" by the Cauchy-Schwarz inequality; the paper cites them only for their Theorem 5. Gaitan-Lie (arXiv:1903.11002, non-flat smooth curves) is listed in the problem sheet P063 but not here. I have not read it.

## 3. Statement by statement; on what the constants depend

**Estimates (2.1), (2.2).** Constant $`\|w\|`$. Correct for complex $`w\in L^2`$ and also for $`\alpha`$ that is only measurable.

**(iv) ⇒ (i), (iv) ⇒ (ii).** No constants. The Hilbert-Schmidt kernel is right; (2.3) needs symmetric frequency sets, and only such sets are used.

**(i) ⇒ (iv) without (H).** Correct.
- *Localization.* $`\sum_k\eta_k=1`$ by Poisson, since $`\hat\eta(m)=0`$ for integers $`m\ne0`$. On $`I_m`$ only the values of $`f,g`$ on $`I_m^*`$ enter. The spectrum of $`f\eta_k`$ avoids $`(-N+1,N-1)`$, because the support of $`\hat\eta`$ is in $`(-1,1)`$.
- *Sum over k.* There are $`2k_0+1\le3k_0`$ indices with $`|k-m|\le k_0`$; the others give $`\sum_{|k-m|>k_0}(1+|k-m|)^{-2}\le Ck_0^{-1}`$. A point lies in at most $`2L+2`$ of the intervals $`I_m^*`$, because these have length $`2L+1`$.
- *Riemann-Lebesgue step.* $`\xi\mapsto e(\xi\alpha)w`$ is continuous from $`[-M,M]`$ to $`L^1`$, so the set is compact and the lemma is uniform on it. If $`\hat h`$ vanishes on $`(-N,N)`$, then $`|\xi+\xi'|\ge N`$ gives $`|\xi'|\ge N-M\ge N/2`$. Right.
- *Constants.* $`C`$ depends on $`L,\|w\|,\eta`$; $`s_M(N)`$ depends on $`\alpha,w,M`$. The order is $`N\to\infty`$, then $`k_0\to\infty`$ in Step 1, and $`N\to\infty`$, then $`M\to\infty`$ in Step 2. Only (D) for $`Q=[0,1]`$ is used. No rate is claimed, and none follows without more work.

**Section 3 and Remark 2.** Correct. The lower bound for (D) is $`|\Lambda_P|/(\|\varphi_1\|\|\varphi_2\|\|\varphi_3\|)`$ for every $`N`$; for the norm of L¹(Q) the factor $`\|\varphi_3\|`$ becomes $`\|\varphi_3\|_\infty`$. The proof uses $`c\ne0`$ (substitution $`z=e^{cx}`$) and $`B\ne0`$ (for $`h_t\to0`$ weakly). $`A\ne0`$ is not used; if $`A=0`$, then $`\alpha'=0`$ almost everywhere on $`P`$, and (H) fails. For a discontinuous weight the choice of $`\varphi_1,\varphi_2,\varphi_3`$ in line 255 is right. (H) is not used. The reference to Wang's Proposition 2.1 is correct.

**Lemma 3.** Correct. The constant 16 = 7 + 9 is absolute. I checked by enumeration for $`m=1,\dots,8`$ that the 16 products contain every admissible triple exactly once.

**(5.2), Lemma 4.** Correct. The constant in (5.2) is $`\|w\|_\infty/\kappa_-`$. In Lemma 4, $`\delta=\delta_1/(2X^3)`$, $`\delta_1=\delta_0/(8m_0^2)`$, $`J=[-m_0,m_0]`$; these depend on $`w,\alpha,I,\delta_0`$. In (5.4) one even gets $`t^{-7/2}`$. The three terms of the truncation each cost $`CX^{-1/3}`$, because the other two functions stay bounded in $`L^{3/2}`$ by $`|J|^{1/6}`$. The sum over $`𝐦`$ is absolutely convergent, so the comparison with the cubes $`[-k,k)^3`$ is legitimate.

**Lemma 5.** Correct. $`C`$ depends on $`\alpha,I,\|w\|_2,\theta`$ and on the minimum of $`c_\theta`$ on $`\alpha'(I^+)`$, not on $`r,\lambda,F^i`$. Only $`F^1`$ has to be band-limited, because only in $`F^1`$ the argument is linearized. The error $`|\varsigma|\le2r\,\omega(2r)`$ uses only that $`\alpha`$ is C¹. In (6.6) the substitution needs $`a=\alpha'(y)\ne0`$, which holds on $`I`$.

**Section 7, Lemma 6.** Correct. $`C`$ depends on $`\alpha,I,w,J,\theta,\chi_0`$, not on $`n,\eta`$; $`C_\eta`$ depends on $`\eta`$; $`o_\eta(1)\to0`$ for fixed $`\eta`$.

**Lemma 7.** Correct, no constants. The rule "take the half with the larger measure" makes each step measurable. An atom $`x`$ is found from every dyadic interval that contains $`x`$ and has measure less than $`2\mu_p(\{x\})`$.

**Lemma 8.** Correct. Absolute numbers: $`1/100\to1/50\to1/25`$; additivity needs $`3/25<1/4`$; final measure at least $`1/2-1/25-1/100=9/20`$ in the rescaled variable. $`\ell(s)`$ does not depend on the choice of $`p_s`$, and $`s\mapsto p_s`$ need not be measurable; the paper avoids this point correctly.

**Proposition 9.** Correct. $`a,b`$ depend on $`w`$, on the chosen subsequence and on the pair $`(i,j)`$. It needs $`\alpha'\notin\{0,1\}`$ on $`I`$, but not (H).

**Section 9.** Correct. The constants of Sections 5 to 7 blow up when $`I`$ approaches $`\{\alpha'\in\{0,1\}\}`$. This does no harm: Proposition 9 is used only qualitatively, for one compact interval and one bounded weight at a time, and $`𝒢`$ is closed in $`L^2`$.

**Proposition 10.** Correct for every real $`a\notin\{0,1\}`$. $`|𝒞|=5/6`$. The weight is $`\tau=\varphi_0`$, and $`\varphi_0>0`$ exactly on $`(0,1)`$, so $`U=(0,1)`$ is literally true. $`\alpha\in C^\infty`$ because $`8^{k(1+j)}2^{-k^3}`$ is summable for every $`j`$. In (b) the argument at the end points of a gap is right: $`\beta`$ is smooth, nonnegative and 0 there, so $`\alpha'=a`$ and $`\alpha''=0`$. In (c) the distance of $`q_mb(y)`$ from the integers on $`𝒞`$ is at most $`\sum_{k>m}2^{k-1+m^3-k^3}`$. The two proofs of Section 3 really need only the facts listed in line 260, and these hold for $`f_m,g_m,h_m`$.

**Example (a).** Correct; I checked all three cases, including $`c<0`$ with $`t`$ even, where $`y\to+\infty`$ gives $`B=0`$. **(b)** Correct: $`e^{x+\alpha(y)}=e^x+e^{x+y}`$. **(c)** Correct, and the statements about Wang's Theorem 1.3 and Section 7.2 are right.

**The projective tensor product (line 83).** Correct: the closed unit ball is the closed absolutely convex hull of the products $`f\otimes g`$, so its image lies in the closed absolutely convex hull of the set in (K), which is compact by Mazur's theorem. The converse is trivial.

**Section 10.2.** Correct. The derivative on $`E_k`$ is independent of the choice up to null sets. (H) and (iii) pass to $`(\alpha_k,w1_{E_k})`$, and the form does not change if $`\alpha`$ is replaced by $`\alpha_k`$ there. In the converse direction only measurability of $`\alpha`$ is used, and the change for $`\alpha`$ unbounded on $`U`$ works by dominated convergence. The statement on locally Lipschitz maps is the usual C¹ Lusin property (Rademacher, Lusin, Egorov, Whitney); it is correct.

## 4. The questions on the heart of the proof

**Is the order "first Cauchy-Schwarz, then the limit" respected everywhere? Yes.** The Cauchy-Schwarz inequality is applied in (7.4) for fixed $`n`$. Everything up to (7.9) is still for fixed $`n`$. Then $`n\to\infty`$ for fixed $`\eta`$ and fixed $`\widetilde W`$, then $`\widetilde W\to W`$ in $`L^1`$, then $`\eta\to0`$. In the limit only products of two measures occur; no weak limit of a product of three densities is taken. The small $`\zeta`$ are removed before one function is removed. This is necessary, since the index $`i_0`$ with the high frequencies may be the index $`k`$ that disappears.

**The scale r<sub>n</sub>.** $`M_n\to\infty`$, $`r_n\to0`$ and $`(1+M_n)\,\omega(2r_n)\to0`$ hold together because $`\omega`$ is monotone and $`r_n\le\lambda_n^{-1/2}`$. This is the only place where the C¹ hypothesis has to be used with care, and it is done correctly.

**Weak convergence of products, tightness.** Tightness in $`\xi`$ comes from the band limit, in $`p`$ from (P3). The weak convergence of the product measures is proved correctly. $`W`$ is not continuous; the replacement by $`\widetilde W`$ uses that the $`p`$-marginals of $`\mu^i_n`$ and $`\mu^i`$ have densities at most $`C`$, uniformly in $`n`$. This comes from the $`L^\infty`$ bound of Lemma 4 and is the reason why Lemma 4 is needed.

**Atoms.** If the integral in Lemma 6 is positive, then for a set of positive measure of $`(p,q)`$ there is an atom $`\xi_2\ne0`$ of $`\mu^j_q`$ such that $`\rho(p-q)\xi_2`$ is an atom of $`\mu^i_p`$. The cut-offs $`\chi`$ guarantee $`\xi_2\ne0`$. A countable choice then gives one pair of measurable functions on a set of positive measure.

**Is every function measurable that is treated as measurable? Yes.** $`w`$ is made Borel by a change on a null set, so $`W`$ is Borel; the disintegrations are measurable; $`\xi^{(l)}`$ by Lemma 7; E<sub>0</sub> by Fubini (F8); ℓ by its own characterization in line 647.

**What happens where $`\alpha'`$ is 0 or 1?** This set is null in $`U`$ by (H). $`O=\{\alpha'\notin\{0,1\}\}`$ is open, and only compact intervals in $`O`$ are used. Sections 2 and 3 need no condition on $`\alpha'`$.

**Is (H) used exactly where the paper says? Yes, twice, both in Section 9:** $`|U\setminus O|=0`$ (line 704) and $`c\ne0`$ (line 732). The values 0 and 1 enter only at the first place, all other values only at the second.

**The two exponential relations and $`a=a'`$.** $`u_1'=au_1(1-u_1)`$ and $`u_2'=a'(1-\alpha')u_2`$. At accumulation points of $`Z`$ both derivatives exist and agree, because $`u_1-u_2=0`$ on $`Z`$ and both functions are C¹ near $`Z`$. This does not need a second derivative of $`\alpha`$. The final formula $`e^{c\alpha}=A_2e^{cy}+A_2/A_1`$ is right, and $`cAB\ne0`$.

## 5. Second derivations of the two most critical steps

### A. From "no decay" to Lemma 6, without Lemma 5 and without the scale r<sub>n</sub>

Let $`w\notin𝒢`$ and take the data of Lemma 4; $`h_n=1/\lambda_n`$, $`D=\frac1{2\pi i}\partial`$. Let $`\{i,j,k\}=\{1,2,3\}`$, $`\gamma=\gamma_{ij}`$, $`(p,q)=(\pi_i,\pi_j)`$, $`K=\gamma(I)`$ and $`\beta=\gamma_{kj}\circ\gamma^{-1}\in C^1(K)`$. Then $`\pi_k=q+\beta(p-q)`$, and
```math
\beta'=-\kappa_i/\kappa_k,\qquad1-\beta'=-\kappa_j/\kappa_k\qquad(\text{at }\gamma^{-1}(p-q)).
```
With $`m=(w/|\kappa_k|)\circ\gamma^{-1}`$ on $`K`$, $`m=0`$ elsewhere, $`u_n=F_n^i(p)F_n^j(q)`$ and $`v_n=F_n^k(q+\beta(p-q))`$ we have $`\Lambda_w(F_n^1,F_n^2,F_n^3)=\iint m(p-q)\,u_nv_n\,dp\,dq`$. $`C`$ does not depend on $`n`$ and on the auxiliary functions $`\tilde m,m_1`$ below.

*Step 1 (smooth weight).* For $`\tilde m\in C_c^\infty(\mathrm{int}\,K)`$ with $`|\tilde m|\le\|m\|_\infty`$,
```math
\Bigl|\iint(m-\tilde m)(p-q)u_nv_n\Bigr|\le C\iint|m-\tilde m|(p-q)\bigl(|F_n^i(p)|^2+|F_n^j(q)|^2\bigr)\le C\|m-\tilde m\|_{L^1}.
```

*Step 2 (compact support).* Let $`\varphi\in C_c^\infty(ℝ^2)`$, $`0\le\varphi\le1`$, $`\varphi=1`$ if $`p`$ and $`q`$ have distance at most 1 from $`J`$. Let $`m_1\in C_c^\infty(\mathrm{int}\,K)`$, $`0\le m_1\le1`$, $`m_1=1`$ on supp $`\tilde m`$, and $`V_n=\varphi\,m_1(p-q)\,v_n`$. By (P1), $`\|V_n\|\le C`$. By (P3) and $`\iint|\tilde m(p-q)||a(p)||b(q)|\le\|\tilde m\|_{L^1}\|a\|\|b\|`$ we get $`\iint\tilde mu_nv_n=\langle\tilde mu_n,\overline{V_n}\rangle+o(1)`$.

*Step 3 (semiclassical measures).* $`u_n`$ has no frequencies outside $`\{|h_n\xi_1|,|h_n\xi_2|\le2\}`$, and $`V_n`$ has support in a fixed compact set. So, for a subsequence, the pair $`(u_n,\overline{V_n})`$ has a matrix valued semiclassical measure at the scale $`h_n`$, and $`\lim\langle\tilde mu_n,\overline{V_n}\rangle=\int\tilde m(p-q)\,d\nu_{u\bar V}`$. This matrix is nonnegative, so $`|\nu_{u\bar V}(A)|^2\le\nu_{uu}(A)\,\nu_{\bar V\bar V}(A)`$ for Borel sets $`A`$. Moreover $`\nu_{uu}=\mu^i\otimes\mu^j`$, where $`\mu^i`$ is the semiclassical measure of $`F_n^i`$. By (P1) its $`p`$-marginal has a density at most $`C`$.

*Step 4 (an exact first order equation).* By the chain rule $`(1-\beta')\,\partial_pv_n=\beta'\,\partial_qv_n`$ on $`\{p-q\in\mathrm{int}\,K\}`$. By Bernstein's inequality $`h_n\nabla v_n`$ is bounded. So $`\bigl((1-\beta')h_nD_p-\beta'h_nD_q\bigr)V_n=O(h_n)`$ in $`L^2`$. The coefficient $`\beta'`$ is only continuous. Replace it by a smooth $`b^\varepsilon`$ with $`|b^\varepsilon-\beta'|\le\varepsilon`$ on supp $`m_1`$. The error is at most $`C\varepsilon`$ in $`L^2`$, because $`h_n\nabla V_n`$ is bounded. So $`|\int a\,((1-b^\varepsilon)\xi_1-b^\varepsilon\xi_2)\,d\nu_{VV}|\le C_a\varepsilon`$ for every symbol $`a\in C_c^\infty`$. With $`\varepsilon\to0`$ we see that $`\nu_{VV}`$ is carried by the set where $`(1-\beta')\xi_1=\beta'\xi_2`$, that is, by
```math
𝒦=\{\kappa_j\,\xi_1=\kappa_i\,\xi_2\}.
```
$`𝒦`$ is invariant under $`\xi\mapsto-\xi`$, so $`\nu_{\bar V\bar V}`$ is carried by it as well.

*Step 5 (conclusion).* Steps 1 to 4 give $`\delta\le C\|m-\tilde m\|_{L^1}+C\bigl(\int_{𝒦}|\tilde m(p-q)|^2\,d\mu^i\otimes\mu^j\bigr)^{1/2}`$. Let $`\tilde m\to m`$ in $`L^2`$; by the bounded marginal density the integral converges. Hence
```math
\delta^2\le C\int_{𝒦}W(p-q)\,d\mu^i\otimes\mu^j .
```

*Step 6 (frequency zero).* On $`𝒦`$ we have $`\xi_1=0`$ if and only if $`\xi_2=0`$. If $`i_0\in\{i,j\}`$, then $`\mu^{i_0}(\{|\xi|<\frac14\})=0`$ by (P2). If $`i_0=k`$, write $`F_n^k=h_nDG_n`$, where $`G_n`$ comes from $`f_n^k`$ by the multiplier $`\chi_1(h_n\xi)/(h_n\xi)`$, so $`\|G_n\|_\infty\le C`$. Since $`\beta'+(1-\beta')=1`$, we have $`v_n=(h_nD_p+h_nD_q)[G_n(q+\beta(p-q))]`$ exactly. Hence $`\nu_{VV}=(\xi_1+\xi_2)^2\nu_{gg}`$, where $`\nu_{gg}`$ is the measure of $`\varphi m_1G_n(\pi_k)`$, and $`\nu_{VV}`$ does not charge $`\{\xi=0\}`$. So in all cases the integral in Step 5 can be restricted to $`𝒦\cap\{\xi_1\xi_2\ne0\}`$. This is Lemma 6 with $`1_{\{\xi_1\xi_2\neq0\}}`$ in place of $`\chi(\xi_1)\chi(\xi_2)`$, which is all that Proposition 9 needs. $`\square`$

Here the Cauchy-Schwarz inequality is the positivity of the matrix measure, and the C¹ hypothesis enters only through the continuity of $`\beta'`$. The method is close to the sketch in Section 6 of Joly-Métivier-Rauch, now for maps of class C¹. It is different from the paper and from the second derivation in the earlier audit.

### B. Lemma 8 without measurability of ℓ and without Steinhaus's theorem

Proceed as in the paper up to (8.2). By Lusin's theorem there is a compact $`K\subset[-\frac12,\frac12]`$ with $`|[-\frac12,\frac12]\setminus K|\le\frac1{100}`$ such that $`\Phi|_K`$ is continuous; let $`\omega_K`$ be its modulus of continuity. Let $`s,s'\in B_0`$. The set of all $`z\in B_0\setminus(\Omega_s\cup\Omega_{s'})`$ with $`z+s\in K`$ and $`z+s'\in K`$ has measure at least $`\frac12-\frac2{25}-\frac2{100}=\frac25>0`$. For such a $`z`$, (8.2) gives
```math
|\ell(s)-\ell(s')|=|\Phi(z+s)-\Phi(z+s')|\le\omega_K(|s-s'|).
```
So ℓ is continuous. It is additive, hence $`\ell(s)=as`$ on $`B_0`$, and the proof ends as in the paper. If Φ is continuous, take $`K=[-\frac12,\frac12]`$. $`\square`$

### C. For continuous Φ, Lemma 8 follows from Wang's Lemma 3.1

We may assume that $`E`$ is bounded, $`E\subset P\times Q`$ with bounded intervals $`P,Q`$. Two applications of the Cauchy-Schwarz inequality give
```math
\int 1_E(p,q)1_E(p',q)1_E(p,q')1_E(p',q')\,dp\,dp'\,dq\,dq'\ \ge\ \frac{|E|^4}{|P|^2|Q|^2}>0 .
```
For the points in this set put $`x=p'-q`$, $`y=p'-q'`$, $`t=p-p'`$. Then $`x+t=p-q`$ and $`y+t=p-q'`$; all four numbers are in $`Y`$, and $`\Phi(x+t)-\Phi(x)=u(p)-u(p')=\Phi(y+t)-\Phi(y)`$. The linear map $`(p,p',q,q')\mapsto(x,y,t,p)`$ has determinant $`\pm1`$, so by Fubini the set of these $`(x,y,t)`$ has positive measure. Wang's Lemma 3.1 with $`F=\Phi`$, $`S=Y`$ gives the claim. I also checked the proof of Wang's Lemma 3.1; it is correct. $`\square`$

## 6. Comparison with other work

Every sentence of Section 1 about other papers was compared with the source, at the cited place and in the cited version. All of them are correct, except for the points in F1, F2, F5 and F6. No sentence claims more than the theorem behind it, apart from the missing "not affine" in F2(a).

- **Wang**, hexagon:2612.09441v1 (27 December 2026, 15 pp.) and v2 (30 December 2026, 20 pp.). Theorem 1.1 is the same in both. Checked: (1.3), $`(D_1)`$, $`(D_2)`$, (2.1), Proposition 2.1, Section 2.2, Lemmas 3.1 and 3.2, Theorems 1.2 and 1.3 with the text after them, Section 7 (new in v2: Propositions 7.1 and 7.3 to 7.5, Corollary 7.2). Priority is stated clearly, in the title, the abstract, line 104 and the head of Theorem 1. The two additions, weights in $`L^2`$ and property (iv), are described as easy, which is fair. With F1 and F5 the credit is complete.
- **Joly-Métivier-Rauch**, announcement (Numdam, exposé III, 23 November 1993): Proposition 2.2, Théorèmes 4.1, 5.1, 6.4, Lemme 6.3. The description of the common architecture in line 153 is accurate and generous. With F2 the credit is complete. The Annals paper of 1995 is not open; I have not read it. The paper says the same about itself.
- **Christ**, arXiv:2007.12753v2 (31 March 2022): Theorem 4.2, Corollary 4.3, footnote 4, the text before Question 4.1 (the $`L^{3/2}`$ bound), Sections 7 to 11. Correct.
- **Christ-Zhou**, arXiv:2203.16725v2 (7 April 2022): Theorem 2.2, Lemma 2.3. Correct. If $`\alpha`$ is real and not affine, a complex relation forces $`a`$ to be real, so "compare (iii)" is justified.
- **Hsu-Lin**, arXiv:2410.15791v2 (18 July 2026): Theorem 1.1. Correct.
- **Durcik-Guo-Roos**, arXiv:1704.01546v3 (13 January 2019): Lemma 1.4 and the text after it. Correct for Bourgain's estimate in line 85; see F6 for line 157.
- **Durcik-Roos**, arXiv:2210.01326v1 (4 October 2022), Theorem 1; **Christ-Durcik-Roos**, arXiv:2008.10140v2 (14 November 2020), Theorem 5. Correct.
- **Bourgain**, IHES/M/87/3 (February 1987): see F4. The quotation is exact.
- **Problem sheet P063**: the quotation and the statements in Sections 1.4 and 1.5 are correct. The $`C^2`$ criterion does imply (H) and (iii), as line 157 says.
- **Bibliography**: volumes, pages, DOIs and version dates agree with Crossref and arXiv.

## 7. Computer checks (illustration, not proof)

- `exact_checks.py` (exact arithmetic and symbolic computation), all as claimed: the signs $`\gamma_{ij}'=\pm\kappa_k`$ and the formulas for $`\beta'`$ for all six permutations; the algebra of Section 9; the phases in (3.1) and the ratio $`1:-\alpha':\alpha'-1`$; the web curvature $`\kappa'`$; the 16 products of Lemma 3; the numbers in Lemmas 4 and 8; $`|𝒞|=5/6`$; the distance of $`q_mb(y)`$ from the integers on $`𝒞`$, at most $`1.6\cdot10^{-2}`$, $`7.7\cdot10^{-6}`$, $`5.9\cdot10^{-11}`$ for $`m=1,2,3`$.
- `lemma5_check.py`: (6.6) holds up to $`5\cdot10^{-14}`$ for four values of $`a`$. For $`\alpha=y^2`$, $`\lambda=200`$, $`|\Lambda|=0.0256`$, the error in (6.4) is 0.0110, 0.0033, 0.0008 for $`r=0.05,0.025,0.0125`$, far below the bound of Lemma 5.
- `prop10_check.py`: $`\int\tau\,e(q_mb)=0.861,\,0.764,\,0.701,\,0.661`$ for $`m=1,\dots,4`$, and $`\int_{𝒞}\tau=0.660`$. For $`m=4`$ the integrals over the first gaps, which oscillate extremely fast, were set to 0.
- `dichotomy.py`: lower bounds for $`\sigma_w(\lambda)`$, $`\lambda=16,\dots,512`$, by alternating maximization, high frequencies in $`f`$. $`y^2+y/4`$: 0.473 decreasing to 0.332. $`\log(1+e^y)`$: constant 0.696. $`\log(1+e^y)`$ only on a fat Cantor set: 0.477 decreasing to about 0.31, with no clear decay at the end. This is compatible with the theorem and proves nothing.
- `wang_lemma31_vs_lemma8.py`: the identities in derivation C and the equality of Wang's $`F`$ with Φ.
- The text of the `.pdf` agrees with the `.tex`.

## 8. Is the paper readable?

Yes. An expert who sees it for the first time can follow it without other texts. Section 1.6 gives the right picture, the choice of constants is explained, and each section says what it needs. Points that cost time:

- The order of the three limits in Section 7 is visible only at the end of the proof of Lemma 6 (F9).
- Some letters have several meanings: $`a`$ (slope, exponent, translation), $`b`$ (function in Section 10, constant, multiplier in Section 2), $`\eta`$ (Schwartz function in Section 2, parameter in Section 7). This is not serious.
- Section 1.4 is long, but useful because the question of credit is delicate here.
- The proof of (i) ⇒ (iv) and Section 10.2 are not needed for the theorem. The paper says so.

## 9. Limits of this audit

- Not read, because not open: the Annals paper of Joly-Métivier-Rauch (1995) and the journal version of Bourgain's paper.
- Statements about how the proof was found, and by whom it was read, cannot be verified from the text.
- I read Wang's proof of Theorem 1.1 only as far as needed for the comparison (Sections 1 to 3, and the statements in Section 7). This is not an audit of that preprint.
- Everything was done by an AI agent. No human has checked it.

Files of this audit: this report, `NOTES.md` (working notes, not published), `suggested_changes.diff` (F1 to F6, F8, F9 applied to a private copy), `num/` (scripts and outputs; here in `checks/paper-a-audit`).
