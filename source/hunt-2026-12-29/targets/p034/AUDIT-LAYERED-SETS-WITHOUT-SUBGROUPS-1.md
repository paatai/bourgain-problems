*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md`: Sections 0 to 3. The verdict is VALID WITH MINOR FIXES: every numbered statement is valid, and no step of a proof had to be changed. The findings F1 to F6 (wording and notation) are carried out in the published version. The AI agents whom the author had asked to look for errors are called "referees" in the audited version (F5) and readers in the published version. Section 4 contains a second derivation of the critical step in the proof of Theorem 1, the bound for the Fourier coefficients; it was written with knowledge of the text. The programs are in `checks/layered-sets-without-subgroups-1/`. sha256 of the original report: b815d5cbdcd7f0d9f5d331c9f9999224f767430490a6e84ff42e298cc51b4e76.*

# Audit 1 of `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md`: Sections 0 to 3

**Object.** `NOTE-LAYERED-SETS-WITHOUT-SUBGROUPS.md` ("the note"; 76922 bytes, sha256 `1653f278bc2e35d5333fec1bb580a70cd657f4984d14b3a1d7d7793202733e9f`) and a file of the author with proposed sentences for the problem sheet and for two other notes ("the proposal"; it is not published). The sources were read in their public versions of 31 December 2026: [LS], [QR], [SD], [SF], [Q] completely, [T] Sections 1, 2 and the statement and the end of the proof of Theorem 2. Their theorems are taken as given; I checked that they are quoted correctly and used under their hypotheses. I read the whole note, my part line by line. I knew the text, so this is not an independent reconstruction. I did not look for the reports of the AI agents whom the author had asked before the audits.

## 0. Verdict

| Item | Verdict |
|---|---|
| Section 0: Facts 1 to 3, Theorem Q as quoted, (0.1) | **VALID** |
| Definition of $`R`$-free, (a) and (b), and the remarks on it | **VALID** |
| Theorem 1 in the sense (a) | **VALID** |
| Theorem 1 in the sense (b) | **VALID** |
| Lemma A | **VALID** |
| Corollary 1 | **VALID** |
| Corollary 2, first part (all groups) | **VALID** |
| Corollary 2, second part, (1.1) and (1.2) | **VALID** |
| Examples: intervals, letters, with (3.1) | **VALID** |
| Lemma 3.1 (a), (b) | **VALID** |
| Lemma 3.2 | **VALID** |
| Proposition 3.3 | **VALID** |
| Corollary 3 | **VALID** |
| Corollary 4 | **VALID** |
| Corollary 5 | **VALID** |
| Example of Corollary 5 (random code) | **VALID** |
| Text around the statements (header, "In plain words", notation, item 1 of the proposal) | **VALID WITH MINOR FIXES** (F1 to F6) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

I found no error and no gap in a statement or a proof. The critical step, the bound for the Fourier coefficients of $`N^t`$, has a second derivation in Section 4 below.

## 1. Findings

**F1. "Few translates" (wording, header; also the proposal, item 1, both versions; should be changed).** The header says that a set with (S) in a torsion-free group "has many elements only in few translates of any given finite set (Corollary 2)". Read literally this is false, because rich translates may overlap. Example: $`\Lambda=\{2^i:i\ge0\}`$ is a Sidon set. Let $`K\ge1`$ be fixed, $`N\ge2^{K+1}`$, $`H=\{0,\dots,N-1\}`$. Each of the translates $`x+H`$ with integers $`-N/2<x\le0`$ contains $`1,2,4,\dots,2^K`$, that is $`K+1`$ elements of $`\Lambda`$; there are at least $`N/2`$ of them, and this is not bounded by $`C(\log N)^2`$. Corollary 2 is right: it bounds $`q(Y)`$, the number of elements of $`\Lambda`$ in $`Y+H`$, and the number of *pairwise disjoint* rich translates. Corrected text of the header:

> It follows that in a torsion-free group a set Λ with A(Λ) = B_0(Λ) has many elements only in few pairwise disjoint translates of any given finite set (Corollary 2).

In the proposal, item 1, "The same holds in all groups for the translates of a finite set A" has the same ambiguity ("so there are at most … such intervals" does not carry over to translates which overlap), and the constants change. Corrected text:

> The same holds in all groups for pairwise disjoint translates of a finite set A with |A| ≥ 2 and |A+A| ≤ D|A|, with log|A| in place of log N, where K and C depend also on D, and in torsion-free groups for pairwise disjoint translates of any finite set H, with …

The LaTeX version needs the same two words ("the same holds for pairwise disjoint translates of every finite set $`H`$"). (The paragraph "Sets of small doubling" in Section 1 has the same short form, but it refers to Proposition 3.3, where "pairwise disjoint" is said.)

**F2. "No signed sum of $`j`$ elements $`x`$ is a sum of $`Rj`$ elements $`\pm h`$" (wording; the proposal, item 1, plain version).** If "$`j`$ elements" means $`j`$ different elements, this condition is weaker than (a) and weaker than (b), and Theorem 1 is not proved under it: the count in case (b) needs the factor $`\lambda_m`$, the count in case (a) needs coefficients up to $`\ell`$. In the note the bracket "two precise versions are given below" repairs the sentence, and the LaTeX version refers to the note; the plain version for the sheet does neither. Corrected text: "no signed sum of j of the elements x (repetitions allowed) is a sum of Rj elements ±h; the exact conditions are in the note".

**F3. "In $`ℤ`$ there are no finite subgroups" (trivial, "In plain words").** Write: "The only finite subgroup of $`ℤ`$ is $`\{0\}`$."

**F4. A file that is not public yet ("What is not proved").** `NOTE-FIRST-PART-IN-ALL-GROUPS.md` was not public when this report was written. Publish it before or together with the note, or omit the half sentence, as the proposal, item 4, says.

**F5. "A referee" (wording).** The header says "The text is not refereed", but Sections 1 and 3 speak four times of "a referee" without explanation; that these are AI agents asked by the author is said only from Section 5 on. Add to Section 0: "'A referee' means in this text one of the four AI agents mentioned at the beginning."

**F6. $`D(\sigma)`$ is not defined (notation, proof of Lemma 3.1(b); also $`D(g)`$ in the proof of Proposition 6.2).** It is the relative entropy of [QR], but Section 0 does not say so, and $`D`$ also denotes a degree (Section 2), the doubling constant (Proposition 3.3) and $`|E_n|`$ (example of Corollary 5); $`\sigma`$ is also the map $`\sigma(n)`$. Add to Section 0: "For a bounded probability density $`g`$ on $`G`$ let $`D(g)=\int g\log g\,dg\le\log\|g\|_\infty`$ (relative entropy); for a measure with the density $`g`$ we write $`D`$ of the measure for $`D(g)`$."

*Optional, no error.* **F7.** Steps (iii) and (iv) of the case (a) can be shortened: all $`j<\alpha p`$ can be treated at once, and a given vector $`s`$ belongs to at most $`\prod_x\binom\ell{s_x}\le\ell^{|s|}`$ families; see Section 4. **F8.** $`R`$-freeness gives $`x\notin H_0`$, so $`0\notin x+H_x`$, and "$`\setminus\{0\}`$" in Theorem 1 is automatic. **F9.** $`K`$ in Corollary 2 must depend on $`\Lambda`$, even for Sidon sets; see Section 8, (4).

## 2. Section 0

* *Fact 1* is [LS], Lemma 0.1, in the notation of [QR], Fact 1: $`N_\delta(F)\le c`$ for all finite $`F\subset\Lambda\setminus\Phi`$, with $`P_\delta`$ the probability measures with $`|\hat\nu|\le\delta`$ off $`0`$. *Fact 2* is [QR], Theorem 2, for finite nonempty $`A\not\ni0`$. *Fact 3:* the quotations of [LS], Lemmas 2.1, 2.2(b), 4.1, 4.3 in Section 2 agree with the source, all of them for arbitrary discrete abelian groups. *Theorem Q* is quoted correctly; torsion is allowed in [Q].
* *(0.1).* For $`k\le q`$: $`kT_0\subset qT_0`$ and $`97q\le97q\cdot3`$. For $`k>q`$: $`u=\lceil k/q\rceil\le2k/q`$, $`\lfloor k\rfloor T_0\subset uqT_0`$, and [SF], Proposition C(a), holds for all integers $`u\ge1`$ in all abelian groups; $`1+\lceil\log_2u\rceil\le2+\log_2u\le3+\log_2(k/q)`$. So (0.1) holds for all real $`k\ge1`$.
* The rules for $`kH_0`$ are right for real $`k`$, too. In Section 2 they are used in the form: if $`k_0`$ is an integer and $`k_0\le R\,j\lambda_m(j)`$, then $`k_0H_0\subset R\,j\lambda_m(j)H_0`$.

## 3. Theorem 1, re-derived

**Order of the constants.** $`(\Lambda,L)\to c_\ast\to(\delta,\Phi)\to(m_1,\theta,d_0)`$, and $`N_1`$ from $`\Lambda`$ alone, $`\to M\to d\to d_1\to K`$; then $`\eta`$ and $`P_1`$ (from $`\delta,d`$) $`\to D,C_d\to\ell\to\alpha\to R`$. Nothing is used before it is chosen, and nothing depends on $`X`$, $`|X|`$, $`H`$ or the $`|H_x|`$. (2.1a) can be satisfied: $`D,C_d,d`$ are fixed when $`\ell`$ is chosen, $`\ell`$ is fixed when $`\alpha`$ is chosen.

**Fibres.** For each $`x`$ at most $`|\Phi|`$ elements $`h`$ have $`x+h\in\Phi`$, because $`h\mapsto x+h`$ is injective; $`K`$ has the summand $`|\Phi|`$. No count over all $`x`$ is made, so it does not matter that one element of $`\Phi`$ may be hit for many $`x`$. Partners: $`Q_i\ne\emptyset`$ gives $`v_i\in2H_0`$; $`\theta_1d_1\le\theta d\le|Q_i|`$ since $`d_1\le9d/\theta`$; so $`|J|\ge\frac r2(\theta_1/2)^{N_1}`$. For $`h\in Q`$ we have $`s(h+v_i)\in H^1_{x_i}`$, so $`\{x_i+sv_i\}_{i\in J}+sQ\subset\Lambda`$, and $`x_i+sv_i=x_{i'}+sv_{i'}`$ would give $`x_i-x_{i'}\in4H_0`$, against (2.3). So $`|J|<N_1`$ and $`r<M`$. Random choice: probability at most $`2d_1^2\mathrm e^{-\theta d}`$ for a pair, at most $`\frac12M|X|`$ pairs, $`d_1^2\le81d^2\theta^{-2}`$; the mean number of bad pairs is at most $`\frac1{16}|X|`$.

**The polynomial.** $`|uP_1(|u|^2)-\psi(u)|\le\frac\eta2`$ for $`|u|\le\sqrt d`$ gives $`|\tilde\psi|\le1`$ and $`|\tilde\psi-\psi|\le\frac{\eta}{1+\eta/2}\le\eta`$. This is needed because $`\psi(S_x)`$ has an infinite spectrum in general, and freeness controls only sums of bounded length.

**(2.5).** Lemma 4.1 of [LS] is applied to the family $`(H''_x-v_x)_{x\in X'}`$: subsets of $`m_1`$-free sets, $`d\ge d_0`$ elements, overlaps smaller than $`\theta d`$ (translation does not change them), arbitrary $`\varepsilon_{xh}\in𝕋`$; the characters $`v_x`$ go into $`\chi`$. Replacing $`\psi`$ by $`\tilde\psi`$ costs at most $`|e|2^{-|e|}\eta\le\frac\delta{12}`$. No freeness of $`X`$ is used here: the mixed moments need only relations *inside* the fibres (of length bounded in terms of $`\delta`$) and small overlaps.

**Coefficients.** The term $`e`$ of $`\widehat{N^t}(\chi)`$ is $`8^{-|e|}t^e\widehat{W_e}(\chi-\sigma(e))`$, it vanishes for $`e\notin E_\chi`$, and $`0\in E_\chi`$ only for $`\chi=0`$. $`E_0=\{0\}`$ by freeness, as $`D\le R`$; so $`N^t\,dg`$ is a probability measure.

*Case (b).* For $`e,e'\in Z^\tau_p`$ the difference $`n`$ has entries in $`\{-1,0,1\}`$. If $`2Dp\le Rj\lambda_m(j)`$, $`j=|n|\ge1`$, then (2.6) contradicts (b). So $`j\le j\lambda_m(j)<b\le p/100`$, and $`2^j\binom mj\le\mathrm e^{j\log2+j\lambda_m(j)}\le\mathrm e^{1.7b}`$; $`1+b\,\mathrm e^{1.7b}\le\mathrm e^{2.7b}`$. Averaging over $`\tau`$ gives $`|Z_p|\le2^p\mathrm e^{0.03p}`$. The bound does not depend on $`m`$; this is what $`\lambda_m`$ is for.

*Case (a).* $`|n|<2Dp/R\le\alpha p`$ uses only entries of modulus $`\le2\le R`$. (i) is right for real $`\alpha p\in(0,p]`$. (ii) Each of the at most $`2p`$ brackets $`e_xx+w_x`$, $`x\in I`$, lies in $`(D+1)T_0`$, so $`k=2(D+1)p`$. (iii) A pair $`(f,w^f)`$ fits a random labelling with probability $`\prod\frac1{2|\Omega_x|}\ge(2C_d)^{-j}`$. (iv) If $`s\ne s'`$ give the same sum, $`n=(\tau_x(s_x-s'_x))`$ has entries of modulus $`\le\ell\le R`$ and $`\sigma(n)=-\sum(s_x-s'_x)r_x\in D|n|H_0`$, against (a). (v) $`2^v\binom{\ell k+v}v\le(2\mathrm e(1+\ell k/v))^v`$ and $`\ell k/v\le2\ell(D+1)`$. The number of values of $`j`$ is smaller than $`\alpha p`$. All constants fit: $`|Z_p|\le\mathrm e^{0.06p}`$.

Then $`|\widehat{N^t}(\chi)|\le\frac{5\delta}{12}\sum_p(\mathrm e^{0.07}/2)^p<0.49\,\delta`$.

**End.** Only $`e=-𝟏_x`$ survives the integration over $`t`$; $`\frac18(\frac14-\frac1{20})=\frac1{40}`$. $`|F'|=d|X'|`$ by (2.3). The lower bound holds for every $`\varepsilon`$, so one may average over $`\varepsilon`$ afterwards; $`\frac1{50}(\frac{16}{15})^{1/2}<\frac1{48}<\frac1{40}`$.

**Where freeness is used, and with which $`n`$.**

| Place | $`n`$ | $`\sigma(n)`$ lies in | needed in (a) | needed in (b) |
|---|---|---|---|---|
| (2.3); partners; $`\lvert F'\rvert=d\lvert X'\rvert`$ | $`𝟏_x-𝟏_{x'}`$ | $`4H_0`$ | $`R\ge2`$ | $`R\ge2`$ |
| $`\int N^t=1`$ | $`e\in\{-1,0,1\}^{X'}`$, every length | $`D\lvert e\rvert H_0`$ | $`R\ge D`$ | $`R\ge D`$ |
| Lemma A, (b) | $`e-e'`$ with fixed signs, entries $`-1,0,1`$ | $`2DpH_0`$ | – | few $`n`$ with $`\lvert n\rvert\lambda_m(\lvert n\rvert)<2Dp/R`$ |
| Lemma A, (a), distance | $`e-e^0`$, entries $`\le2`$ | $`2DpH_0`$ | $`\lvert n\rvert<2Dp/R`$ | – |
| Lemma A, (a)(iv) | $`(\tau_x(s_x-s'_x))`$, entries $`\le\ell`$ | $`D\lvert n\rvert H_0`$ | $`R\ge\ell,D`$ | – |

So coefficients $`-1,0,1`$ are enough at every place in case (b).

**Special points.** *The element 0:* $`\Phi\supset\Lambda\cap\{0\}`$; moreover freeness excludes $`x\in H_0`$, so $`0\notin x+H_x`$. $`x\in H`$ is excluded by the hypothesis (take $`n=𝟏_x`$). *Overlapping sets* $`x+H_x`$ are excluded by (2.3). *Torsion:* the theorem is claimed for all groups, and the proof holds for them. (a) is never satisfied if some $`x\in X`$ has an order $`\le R`$. In (b) elements of order 2 are allowed: then $`e_x=1`$ and $`e_x=-1`$ give the same character but different $`e`$, and $`|Z_p|=2^p`$ really occurs ($`X`$ independent modulo $`H`$ over the field with two elements). The factor $`2^p`$ in Lemma A and the $`\frac14`$ (not $`\frac12`$) in $`N^t`$ take care of this.

## 4. Second derivation of the critical step

The step is: *$`R`$-freeness implies $`|\widehat{N^t}(\chi)|\le\delta`$ for $`\chi\ne0`$.* I derive it with cruder constants, with another bookkeeping (all sizes at once), and with an analytic proof of the main inequality. Everything up to the choice of $`X'`$ and $`H''_x`$, and $`\tilde\psi,\eta,D,C_d,\Omega_x,E_\chi,Z_p`$, (2.5) and (2.6), are as in the note.

**Constants.** $`c_\ast=1/(150\sqrt L)`$. Choose $`\ell\ge2`$ with $`(2\mathrm e(1+2\ell(D+1)))^{2(d+1)}\le2^\ell`$, and then $`R\ge\max(\ell,\,8D,\,4D\log_2(2C_d\ell))`$. Let $`N^t=\prod_{x\in X'}(1+\frac1{12}\mathrm{Re}(t_x\,x\,\tilde\psi(S_x)))`$. The term $`e`$ now has the factor $`24^{-|e|}`$, so by (2.5)
```math
|\widehat{N^t}(\chi)|\le\frac{5\delta}{12}\sum_{p\ge1}12^{-p}|Z_p|\qquad(\chi\ne0),
```
and it is enough to show $`|Z_p|\le6^p`$. The integral of $`p^tN^t`$ becomes at least $`\frac{\sqrt d}{24}\cdot\frac15|X'|=\frac{\sqrt d}{120}|X'|`$, the upper bound $`\frac1{150}(\frac{16}{15})^{1/2}\sqrt d|X'|<\frac{\sqrt d}{145}|X'|`$; the contradiction remains.

**Case (a).** Let $`e^0\in Z_p`$, $`I=\mathrm{supp}\,e^0`$, $`a=2Dp/R`$. For $`e\in Z_p`$ and $`n=e-e^0`$ (2.6) and (a) give $`n=0`$ or $`|n|<a`$; so $`|\mathrm{supp}\,e\setminus I|\le a`$. There are at most $`3^p`$ possibilities for $`e|_I`$. Let $`ℒ`$ be the set of the pairs $`(f,w)`$, $`f=e|_{X'\setminus I}`$, $`w=(w^e_x)_{x\in\,\mathrm{supp}\,f}`$, $`e\in Z_p`$; so $`|Z_p|\le3^p|ℒ|`$. Choose labels $`(\tau_x,r_x)\in\{\pm1\}\times\Omega_x`$ at random. A pair fits (that is, $`f_x=\tau_x`$, $`w_x=r_x`$ on $`\mathrm{supp}\,f`$) with probability at least $`(2C_d)^{-a}`$, and a fitting pair is determined by its support. So for some labels the set $`𝒥`$ of the supports of the fitting pairs has at least $`(2C_d)^{-a}|ℒ|`$ elements. Let $`y_x=\tau_xx+r_x`$ and $`u_J=\sum_{x\in J}y_x`$. As in (ii) of the note, $`u_J\in kT_0`$ for $`J\in𝒥`$, with $`k=2(D+1)p`$ and $`|T|\le v=(d+1)p`$.

*Main inequality:* $`|𝒥|^\ell\le\ell^{a\ell}\,|\ell kT_0|`$.

*Proof by analysis.* For $`s\in\{0,\dots,\ell\}^{X'\setminus I}`$ let $`\nu(s)`$ be the number of the $`(J_1,\dots,J_\ell)\in𝒥^\ell`$ with $`\sum𝟏_{J_i}=s`$. Then $`\nu(s)\le\prod_x\binom\ell{s_x}\le\ell^{|s|}\le\ell^{a\ell}`$ and $`\sum_s\nu(s)=|𝒥|^\ell`$. By (a) the elements $`\sum s_xy_x`$ are different for different $`s`$ (as in (iv) of the note). Let $`F=\sum_{J\in𝒥}u_J`$, a trigonometric polynomial on $`G`$. Hence
```math
\int_G|F|^{2\ell}dg=\sum_s\nu(s)^2\le\ell^{a\ell}|𝒥|^\ell .
```
The spectrum of $`F^\ell`$ is contained in $`\ell kT_0`$. At the neutral element of $`G`$ all characters are $`1`$, so by the Cauchy–Schwarz inequality and Parseval
```math
|𝒥|^\ell=F(0)^\ell\le|\ell kT_0|^{1/2}\Bigl(\int_G|F|^{2\ell}dg\Bigr)^{1/2}\le|\ell kT_0|^{1/2}\bigl(\ell^{a\ell}|𝒥|^\ell\bigr)^{1/2},
```
which is the assertion. (*Proof by counting:* $`|𝒥|^\ell=\sum_s\nu(s)\le\ell^{a\ell}\cdot\#\{s\}`$, and the $`s`$ inject into $`\ell kT_0`$.) $`\square`$

*Conclusion.* $`|\ell kT_0|\le(2\mathrm e(1+\ell k/v))^v\le(2\mathrm e(1+2\ell(D+1)))^{(d+1)p}\le2^{p\ell/2}`$. So
```math
|Z_p|\le3^p(2C_d)^a\,\ell^a\,2^{p/2}=3^p\,(2C_d\ell)^{2Dp/R}\,2^{p/2}\le3^p\,2^{p/2}\,2^{p/2}=6^p .
```

**Case (b).** For a fixed sign vector $`\tau`$ two elements of $`Z_p^\tau`$ differ by an $`n\in\{-1,0,1\}^{X'}`$ with $`|n|\lambda_m(|n|)<b=2Dp/R\le p/4`$ or $`n=0`$. There are at most $`1+b\,\mathrm e^{1.7b}\le\mathrm e^{2.7b}\le2^p`$ such $`n`$. The mean over $`\tau`$ gives $`|Z_p|\le4^p`$. $`\square`$

*Remark (not needed, not proved).* It does not seem to be enough to bound the number of all $`x\notin I`$ that occur in some $`e\in Z_p`$: this number can apparently be of the order $`v\log v`$ (think of vectors of $`\{0,1\}^v`$ in the letters $`T`$), and this would cost a factor $`\exp(a\log\log p)`$.

## 5. Corollaries 1 and 2, Lemmas 3.1 and 3.2

**Corollary 1.** $`C_2L\ge1`$, $`F'`$ is finite, nonempty, $`0\notin F'`$; Fact 2 applies. The last assertion follows since $`q`$ is monotone.

**Lemma 3.1.** (b) $`q(X\cup H)\le q(X)+q(H)`$. [SF], Fact 2, for $`\eta=\frac12`$ gives $`\hat\sigma\ge\frac78`$ on $`X\cup H`$ with a density $`\le4^{C'q(E)}`$. $`1-\mathrm{Re}(uv)\le2(1-\mathrm{Re}\,u)+2(1-\mathrm{Re}\,v)`$ gives $`\mathrm{Re}\,\hat\sigma(x+h)\ge1-\frac28-\frac28=\frac12`$, and [QR], Lemma 2.3, gives $`|Q|\le8D(\sigma)`$. The constant is absolute; no Theorem Q. (a) is right; $`q(H)=0`$ means $`H=\{0\}`$.

**Corollary 2, first part.** $`L=2C_3`$ is absolute, so $`K,R`$ and $`B=2R`$ depend only on $`\Lambda`$. $`\sigma`$ is injective on $`\{|n_x|\le R\}`$, so at most $`|RlH_0|`$ bad vectors have length $`l`$; (0.1) with $`k=Rl\ge1`$. $`C_5`$ depends only on $`R`$. Failure probabilities: $`<\frac14`$ (a support has at least $`|n|/R`$ elements) and $`\le\frac{m_0/4}{(m_0/4)^2}=\frac4{m_0}\le\frac12`$. A sum of bad vectors with disjoint supports is bad, because $`R`$ and the $`|n_a|`$ are integers and $`\sum R|n_a|=R|n|`$; its length is $`<l_\ast`$, so fewer than $`l_\ast`$ elements are removed. $`|X_2|\ge\frac{m_0}4-l_\ast\ge\frac{m_0}8\ge l_\ast\ge q`$, and $`q(X_2+H)\le C_3(|X_2|+q)\le L|X_2|`$ contradicts Corollary 1. So $`C=8(C_5+1)`$. No assumption on the group is used, and $`X`$ and $`H`$ need not be related.

**Lemma 3.2.** $`\int\prod_a(1+2\theta\sum_{k\le B}\mathrm{Re}(ka))=\sum_{n\in𝒩}\theta^{s(n)}`$ is right, the factors are $`\ge0`$ for $`\theta\le\frac1{2B}`$, and Hölder with $`B`$ exponents $`B`$ gives $`\mathrm e^{(2\theta B)^2r/2}=\mathrm e^{2\theta^2B^2r}`$. That $`g\mapsto kg`$ preserves Haar measure needs that $`\Gamma`$ is torsion-free. $`-\frac1{4\mathrm e^2}+\frac1{100}<-\frac1{50}`$. The sum of a disjoint family stays in $`𝒩`$. $`c_B`$ depends only on $`B`$; for small $`r`$ one element is enough, since $`0\notin Q`$ and $`\Gamma`$ is torsion-free.

**(1.1) and (1.2).** (1.1) follows for *every* finite $`Y`$: apply the first part to $`Q_1\subset Q\subset Y`$. (1.2): $`q(E)\le q(Y+H)\le C'q(H)`$, and [T], Theorem 2, is stated for all discrete abelian groups and all finite $`A\subset\Lambda\setminus\{0\}`$. The step from finite $`Y`$ to all rich $`x`$ (used in "In plain words" and for the intervals) is harmless, since the bounds do not depend on $`Y`$.

**Examples without Theorem Q.** Theorem Q enters only through $`|RlH_0|`$. With (3.1), $`q_1\ge q(H)\ge1`$ and $`l_\ast=\lceil C_5q_1\rceil`$ the same proof gives $`Cq_1`$ and $`Cq_1^2`$. (3.1) holds for intervals ($`|kH_0|\le2kN+1`$, $`q_1=C\log N`$) and for letters ($`|kH_0|\le(2\mathrm e(1+\frac{kr}n))^n`$, $`q_1=Cn\log(2+r)`$, because $`1+\frac{kr}n\le(1+r)(1+\frac kn)`$ and $`1+\frac kn\le(1+\frac k{q_1})(1+\frac{q_1}n)`$), with absolute constants. The comparison with [SD] is right. I also looked at `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`: its Corollary 2 has a bound with $`(\log|A|)^2`$, but only for centres which are quasi-independent modulo $`2A-2A`$; it does not contain (1.2) or Proposition 3.3.

## 6. Proposition 3.3

[SD], Theorem 1, gives for $`L=1`$ an integer $`K\ge2`$ which depends on $`\Lambda`$ and $`D`$, and [SD], (5.2), is quoted correctly; I re-derived it (at most $`D^5`$ disjoint translates $`\tau+A`$ in $`3A-2A`$, $`sA-sA\subset\{\tau_1+\dots+\tau_{s-1}\}+A-A`$, at most $`s^{D^5}`$ sums). *Shift:* $`y+A\subset(y+a_0)+A-A`$. *Bad vectors:* for a fixed $`\tau`$ the map $`\sigma`$ is injective on $`\{n:n_x\in\{0,\tau_x\}\}`$ since $`Q`$ is quasi-independent; so there are at most $`2^l|2lA-2lA|`$ of length $`l`$, in every group. *Selection:* $`2^l8^{-l}=4^{-l}`$; the variance of $`|Q_1|`$ is $`\frac7{64}m_0`$, and $`\frac{7m_0/64}{(m_0/16)^2}=\frac{28}{m_0}\le\frac{28}{64}<\frac12`$. *Removal:* the sum of a disjoint family is bad, so fewer than $`l_\ast`$ elements are removed. As $`0\in A-A`$, $`2A-2A\subset2|n|A-2|n|A`$ for $`n\ne0`$; so $`Q_2`$ is quasi-independent modulo $`2A-2A`$, and all its elements are rich. Hence $`m_0\le16(l_\ast+\log|A|)`$. *Shift back:* Lemma 3.1(b) with $`\{-a_0\}`$, $`q(\{-a_0\})=1`$ if $`a_0\ne0`$. The constant in the bound for $`q(Y)`$ depends only on $`D`$, as stated.

## 7. Corollaries 3, 4, 5

**Corollary 3.** $`a\le m/2`$ for all $`m\ge1`$, $`m'\ge1`$, $`\lambda_{m'}\le1+\log m`$, $`\frac12\cdot3^{i-1}\cdot4=2\cdot3^{i-1}>i`$; so (b) holds. $`C_3(m'+\log N)\le C_3(1+\frac2\varepsilon)m'\le Lm'`$. The remark that the statement follows from [SD] is right: $`\frac12R_1N>2N`$ for $`R_1=5`$, and $`\log(N+1)<2\log N`$ for $`N\ge2`$. So is the remark that for $`H`$ of small doubling the hypothesis of [SD] is weaker than $`R`$-freeness, $`R\ge4`$: $`2H-2H\subset4H_0`$. (To compare the conclusions if $`0\notin H`$, one shifts $`X`$ by some $`a_0\in H`$; then $`R\ge5`$ is enough.)

**Corollary 4.** Right. For $`x<x'`$ in $`E`$, not neighbours, $`y_x\le2x`$ and $`y_{x'}\ge9x`$.

**Corollary 5.** Freeness with $`n\in\{-1,0,1\}^{E_j}`$ gives that transversals are quasi-independent, that the $`x+H_j`$ are disjoint, and that they do not contain $`0`$. $`K,R`$ are chosen for $`L=2C_0C_3`$, once for all $`j`$; (S) is used for $`\Lambda`$ as a whole, and Theorem 1 is applied to each block with the same constants. $`1+C_0\le2C_0`$. The groups $`\Gamma_j`$ are arbitrary.

**Example.** $`\sigma(e)\in Rj\lambda(H_n)_0`$ implies $`|\sigma(e)|_1\le\rho_j`$. The largest atom of a binomial law with parameters $`j,\frac12`$ is at most $`\min(\frac12,j^{-1/2})`$. $`\sqrt j\,\lambda\le\frac2{\sqrt{\mathrm e}}\sqrt D`$. *Large $`j`$:* the second summand is $`\frac8{\sqrt{20}}(\log n)^{3/2}n^{-1/6}`$, and $`\frac16>\frac17`$; the exponents are $`-\frac1{14}+\frac{\log3}{20}<0`$. *Small $`j`$:* $`\frac13+\frac27<1`$, so $`\rho_j<\frac n4`$; $`ℙ(\mathrm{Bin}(n,\frac12)\le\frac n4)\le\mathrm e^{-n/8}`$; $`n^{2/7}\log(2D)=o(n)`$. The displayed estimate $`\le2n^{-1/7}`$ holds from $`\log n\approx402`$ on, so "very large" is the right word for $`n_0`$. $`1\le q(H_n)\le Cn\log n\le C_0|E_n|`$ with $`C_0`$ independent of $`n`$, and $`R_n=\log n\to\infty`$. The side remark on a subgroup is right, too: for a set $`S`$ of at most $`n^{1/3}`$ coordinates $`\sigma(e)\inℤ^S`$ would be a sum of $`|e|`$ elements of $`H_n`$; so $`E_n`$ is quasi-independent modulo $`ℤ^S`$.

## 8. Attempts to break the statements

1. *Sidon sets in general.* Let $`|A|\le C_\Lambda q(A)`$ for the finite $`A\subset\Lambda\setminus\{0\}`$. If $`X`$ is $`R`$-free modulo $`H`$, the sets $`x+H_x`$ are disjoint, so $`q(\bigcup(x+H_x))\ge\frac K{C_\Lambda}|X|>L|X|`$ for $`K>LC_\Lambda`$. So for Sidon sets Corollary 1 is elementary, and no Sidon set can contradict it. I know no set with (S) which is not a Sidon set.
2. *Lacunary points with many elements near them.* For $`1\le k\le M`$ let $`\Lambda_{M,k}=\{3^{2M+i}+3^{M+(i-1)k+j-1}:1\le i\le M/k,\ 1\le j\le k\}`$ (a variant of the sets in `NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md`, Remark 1). With $`N=3^{2M}`$ each interval $`[3^{2M+i},3^{2M+i}+N)`$ contains $`k`$ elements. A union of such blocks with $`M_{b+1}>3M_b`$ is quasi-independent, hence a Sidon set (look at the smallest exponent $`M_b+(i-1)k_b+j-1`$ in a relation). If every $`k`$ occurs for infinitely many blocks, there are for every fixed $`k`$ and infinitely many $`N`$ about $`\frac{\log N}{2k\log3}`$ rich intervals at lacunary points. This agrees with (1.1) and shows that $`K`$ in Corollary 3 cannot be smaller than a multiple of $`1/\varepsilon`$ for this set. The note says the same order for Sidon sets.
3. *One set of elements seen from many centres.* If $`x+H\ni\lambda`$ for all $`x\in Y`$, then $`Y\subset\lambda-H`$ and $`q(Y)\le C_3(q(H)+1)`$; no contradiction for arbitrary, for example random, $`H`$.
4. *$`K`$ must depend on $`\Lambda`$.* Let $`\Lambda=\bigcup_s\{x_e+h_a:e\inℰ_s,\ a\in e\}`$ with $`ℰ_s`$ a family of $`K_0`$-element subsets of $`\{1,\dots,s\}`$, $`|ℰ_s|/s\to\infty`$, and all letters independent (different ones for different $`s`$). Every finite $`A\subset\Lambda`$ contains a linearly independent set with $`|A|/K_0`$ elements (one for each $`e`$); so $`\Lambda`$ is a Sidon set. For $`H=\{h_a\}`$ and $`Y=\{x_e\}`$ every $`x_e+H`$ contains $`K_0`$ elements of $`\Lambda`$, and $`q(Y)/q(H)=|ℰ_s|/s\to\infty`$. So (1.1) is false for $`K\le K_0`$. This does not contradict the note.
5. *Order 2:* $`|Z_p|=2^p`$ occurs; Lemma A allows it.

## 9. Computations (evidence only; Python, folder `checks/layered-sets-without-subgroups-1/`)

All scalar inequalities above (interval arithmetic where they are close), and the examples in F1 and in Section 8, (2), for small parameters. The expansion (2.4), the support in $`E_\chi`$ and the formula for $`\iint p^tN^t`$ on 27 random examples in groups $`ℤ/M_1\timesℤ/M_2`$, some with elements of order 2: largest deviation $`2\cdot10^{-15}`$. The main inequality of Section 4 in 400 random cases, with exact integers. Lemma 3.2: the bound for $`\sum\theta^{s(n)}`$ in 720 cases, exact left side. Lemma 3.1(b): largest quotient $`q(X+H)/(q(X)+q(H))`$ found in small sets: $`1.5`$. Proposition 3.3: (5.2), the number of bad vectors and the removal step in groups with and without torsion. For random fibres in $`ℤ`$ with $`|X|=5`$ and $`d=16,64,256`$ the largest coefficient of $`N^t`$ off $`0`$ was $`0.025`$, $`0.013`$, $`0.007`$. No deviation from the text was found.

## 10. Not covered

Sections 4 to 7 and items 2 to 4 of the proposal (read, not audited); the truth of the quoted theorems of [LS], [QR], [SD], [SF], [T], [Q]; the literature.
