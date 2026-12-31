*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `RESULT-3.md`; the remarks F1, F2 and F5 are taken into account in the published version. sha256 of the original report: 263c99a4199062f7aa2d6a87d8f7f693499b212ef01aee38cd2d0692a4c05974.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit A of RESULT-3.md (P156, third part): Sections 0 to 4

30 December 2026.

**Object.** `RESULT-3.md`, sha256 `bb96d9aa…`, 114612 bytes (hash checked). It uses [R1] = the first version of `RESULT.md` (`fd7660e2…`) and [R2] = the first version of `RESULT-2.md` (`dcb4515d…`); both hashes checked.

**My part.** Sections 0–4: hypothesis and example; regions and linear algebra on $`ℤ^2`$; quoted lemmas, Lemma 14b, Lemma 15Z; parameters and statements; Proposition KZ with proof. In addition I checked the hypotheses of KZ at its two uses (Lemma 9Z, Section 9), and the hypotheses of the lemmas of Section 1 at every place where Sections 5–8 use them. I read the rest of the note for the logic only.

**Method.** Three complete line-by-line passes, two of them after a set of tests; in the last one I also re-read the quoted proofs in [R2] (Proposition 1, Lemmas 5, 6, 8, 13, 14) and both uses of KZ. A second derivation of the most critical step (Section 4 below). Exhaustive and high-precision tests (Section 8). I did not look at any other report.

**Where the single points are treated.** (a) regions, Lemmas L, L′, 2Z, 3Z: Section 3 and tests 8.1–8.3. (b) Lemmas 14b, 15Z: Section 3 and tests 8.4, 8.5. (c) Proposition KZ: Sections 4 and 5. (d) its hypotheses at the two uses: Section 6. (e) attempts to break it: Section 7 and tests 8.7, 8.8.

---

## 1. Verdicts

**Part as a whole (Sections 0–4): VALID.**

| Item | Verdict | Comment |
|---|---|---|
| 0.2: quotation of [R2, Prop. 1 (i)–(iii)] | VALID | quoted correctly; I re-read the proofs in [R2], they are correct |
| 0.2: Example $`\cos2\pi x+a\cos2\pi y+b\cos2\pi(x+y)`$ | VALID | |
| Theorem 1Z, Theorem 2Z, Corollary Z (statements, and their deduction in Section 10 from Propositions AZ–EZ) | VALID | conditional on Sections 5–9, whose proofs belong to the other referee |
| 1.1: grids, (1.1), small cells | VALID | |
| Lemma L | VALID | |
| Lemma L′ | VALID | |
| (1.3), Lemma 1Z | VALID | |
| Lemma 2Z | VALID | |
| Lemma 3Z | VALID | |
| Lemma 4Z | VALID | |
| Lemmas 5, 8, 13, 14 (quoted) | VALID | statements agree with [R2]; the last sentence of Lemma 14 is more general than in [R2], and the proof in [R2] covers it; proofs re-read |
| Lemma 14b | VALID | |
| Lemma 15Z | VALID | |
| 3.1–3.3: parameters, $`D_*`$, (3.1)–(3.3) | VALID | |
| Lemma 7Z | VALID | |
| Lemma 16Z | VALID | |
| Proposition KZ (with (F1), (F2) in 4.6) | VALID | |
| Remarks 1–3 after KZ | VALID | |
| Hypotheses of KZ in Lemma 9Z | VALID | |
| Hypotheses of KZ in Section 9 | VALID | |

I found **no gap and no error**. The remarks in Section 2 are about presentation only; none of them is needed for correctness.

---

## 2. Findings

None of the following affects the truth of a statement or the completeness of a proof.

**F1 (4.5, "There is $`u^{(i)}_j\in[j_i,j_i+\delta_2]`$ …"; presentation).** It can happen that $`R_i`$ does not contain $`u_i`$ at all, i.e. $`R_i\inℝ[s,w]`$. This is not exotic: it happens in the author's own Remark 3 for $`k=2`$, if the two obvious relations are taken as $`\Pi_1,\Pi_2`$ (see 7.4 below, $`R_2=1-s^2-w`$). Then $`F^{(i)}_j`$ is a constant of modulus $`\le\eta`$, and a point $`u^{(i)}_j`$ with $`|F_j^{(i)}(u_j^{(i)})|=2\eta`$ cannot exist. The written proof is still correct: the sentence is about $`j\in𝔑_7`$, and in this case $`𝔑_7=\emptyset`$ (directly: then $`a_{i,k_i}=R_i`$, and $`R_i(j_i,s_j,X_j)=0`$ for all $`j\in𝔑_6`$). A reader will stumble here. Suggested addition after "Assume $`𝔑_7\ne\emptyset`$.": *"Then $`R_i`$ contains the variable $`u_i`$, since otherwise $`a_{i,k_i}=R_i`$ would vanish at all points $`(s_j,X_j)`$, $`j\in𝔑_6`$."*

**F2 (4.6, (F2); presentation).** (F2) is formulated for a linear $`\pi`$ and an irreducible $`\Gamma`$, and used for $`(s,w)`$ as functions on $`Y\subsetℂ^4`$, which are affine functions of $`a`$. This is covered: (F2) is applied to the components of $`\Psi^{-1}(Y)`$, the polynomials are multiplied, and $`\Psi`$ is an affine isomorphism, so degrees do not change. Half a sentence would help: *"$`\deg\Psi^{-1}(\Gamma)=\deg\Gamma`$, as $`\Psi`$ is an affine isomorphism."*

**F3 (4.5, degree of $`R_i`$; information).** The bound $`\deg R_i\le2d_1d_2`$ is correct and sufficient. (The degree is in fact $`\le d_1d_2`$.)

**F4 (Lemma L; information).** The hypothesis $`8g_D\le D`$ forces $`D\ge8^{1/(4\varepsilon')}\ge8^{30}`$. This is harmless, because $`D_*`$ in 3.1 may depend on $`\varepsilon'`$ and all uses have $`D\ge D_*`$. It means that the lemma can only be tested for grids with a general gap $`g`$, $`8g\le D`$; the proof uses nothing else.

**F5 (Lemma 2Z for $`V=\emptyset`$; information).** In (ii) one has to read $`\mathrm{dist}(q',\emptyset)=\infty`$, or take $`p=0`$. All uses are consistent with this.

---

## 3. Line-by-line check of Sections 0–3

**0.2, Example.** On a line with primitive direction $`(p,q)`$ the three terms have the frequencies $`|p|,|q|,|p+q|`$ and the amplitudes $`1,|a|,|b|\ne0`$. If all frequencies are nonzero and none occurs only once, all three are equal; $`|p|=|q|`$ gives $`p+q\in\{0,2p\}`$, a contradiction. If exactly one is zero (two zeros would give $`(p,q)=0`$), the other two are equal and the two amplitudes must agree: $`|a|=|b|`$ for $`p=0`$, $`1=|b|`$ for $`q=0`$, $`1=|a|`$ for $`p+q=0`$; all are excluded. By [R2, Prop. 1(ii)] these lines suffice, and by (i) $`v`$ satisfies (H). ✓.

**[R2, Prop. 1].** The proof of (i) (minimal relation between exponentials over the function field $`ℂ(\gamma_1,\gamma_2)`$; the differential $`dh/h`$ has only simple poles, the exact differential $`dG`$ has no simple pole, so both have no poles) is correct. (ii) and (iii) are correct.

**0.3 and Section 10.** Theorem 2Z is C(N) together with (10.1). Theorem 1Z follows from Lemma 17Z, whose proof I checked: $`|m-q|\ge\frac N2-1`$, at most $`4N`$ boundary pairs, a given $`q'`$ is used for at most $`4N`$ points $`m`$, $`J_N`$ is open and the bad set is closed. The induction in Proposition FZ is not circular: $`N_0\le D_1(b(q_*))\le D_1(b(q_i))\le b(q_i)\le D(N)<N`$. Corollary Z(2) takes $`𝒦=\{|e|\le e_0,\ \min_i|e-e_i|\ge\varrho\}`$. ✓ (conditional on AZ–EZ).

**1.1.** $`k\ge1`$ because $`g_N\le N`$; $`k\le N/g_N\le N^{4\varepsilon'}`$; $`|ℛ_N|<2^{k^2}`$. A division into intervals with lengths in $`[2D,4D]`$ exists since the $`N`$-gaps are $`\ge g_N\ge2D`$; an interval of length $`D`$ meets at most two of them. ✓

**Lemma L.** $`0\le w_1-(m_1-h)\le2g_D-1`$; $`h-2g_D+1\ge\frac{D-1}2-\frac D4+1=\frac D4+\frac12`$; $`D-1-h\ge\frac D2-1\ge\frac D4`$ for $`D\ge4`$. If $`a_i\in I_1`$, no other $`a_{i'}`$ is in $`I_1`$, since the gaps are $`\ge2D`$, and $`a_i-w_1=t_j`$ is a grid point. If the first window contains no $`a_i`$, then $`I_1`$ is that window. So $`I_1`$ is cut at most once and at a grid point. At the edge of the big box one of the two parts lies in $`(-\infty,a_0)`$ or $`[a_\mu,\infty)`$, hence outside $`\Lambda`$; the statement remains true because $`Q=\Lambda\cap(\text{box})`$. A pair $`(q,q')`$ with $`q'`$ outside the box has $`q`$ on the side of the box next to $`q'`$, so there are at most $`4D`$ pairs and $`|m-q|\ge\frac D4`$. ✓

**Lemma L′.** For a point $`m_1\in[t_i,t_{i+1})`$ the intervals number $`i\pm2`$ have distance $`>g_N`$, so $`|𝒲|\le9K`$. A connected union of $`\nu`$ cells has diameter $`\le\nu(2g_N-1)+\nu-1`$, so $`\mathrm{diam}\,U_i+2\le2\nu g_N+1\le4\nu g_N`$, and the sum is $`\le4\cdot9Kg_N`$. If $`(q,q')\in\partial_{\Lambda'}U_i`$, the cell of $`q'`$ lies in $`\Lambda'`$ but not in $`𝒲`$. ✓

**(1.3), Lemma 1Z.** $`8D\lambda^{-D/16}\le8De^{-D/16}\le\frac12`$; $`\|\psi\|_\infty\le4\lambda^{D^\beta}\|f\|_\infty`$ gives invertibility and the bound. ✓

**Lemma 2Z.** Free steps have length $`\ge1`$. After a crossing $`\mathrm{dist}(\cdot,V)>\ell>D`$, so two crossings are never consecutive, and between two of them the free length is $`>\ell-D`$; so $`(\nu-1)(\ell-D)\le g`$ and $`\nu h\le h+\vartheta g`$. For the distance estimate everything is projected to one coordinate $`i_0`$ with $`|m_{i_0}-n_{i_0}|=|m-n|`$. *All* crossings of one $`U_i`$, however many, project into one interval of length $`\le\mathrm{diam}\,U_i+2`$; this is the point at which the two-dimensional walk is reduced to a one-dimensional covering, and it is correct. So $`|m-n|\le g+𝒮+D`$, and with $`0<\gamma'-\vartheta\le1`$ the claim follows. If the walk never stops, $`g\to\infty`$ and $`u(m)=0`$. ✓

**Lemma 3Z.** The number of removed sites does not matter in the identities. $`G_\Lambda=0\oplus G'+\binom{I}{-G'B^{𝖳}}S^{-1}(I,-BG')`$ gives $`\|G_\Lambda\|\le g+(1+4g)^2\|S^{-1}\|\le25g^2(1+\|S^{-1}\|)`$ for $`g\ge1`$; the threshold $`50g^2`$ forces $`\|S^{-1}\|\ge1`$. Hadamard for the minors. For $`|V|=1`$ the empty minor is $`1`$. $`S`$ is symmetric but not Hermitian for complex $`z`$; nothing in the proof needs Hermitian matrices. ✓

**Lemma 4Z, Lemma 7Z.** ✓ ($`2\lambda^{2N-4N}<\frac14\lambda^{-N}`$, and $`\gamma_N|m-n|\le N`$.)

**Quoted lemmas.** Lemma 5: Jensen on radius $`\rho/\sqrt K`$, Blaschke product, Harnack with $`\frac{1.1}{0.9}\cdot2a\le3a`$. ✓ Lemma 8: Hurwitz and compactness; needs only that $`v(\cdot,y)-e\not\equiv0`$, which follows from non-algebraicity. ✓ Lemma 13: the resultant $`R_{p_*}`$ of the Weierstrass polynomial and $`\hat Q_*`$ is $`\not\equiv0`$, as otherwise a monic common factor vanishing at the real point $`z_*`$ exists; constants $`Q`$ are allowed. ✓ Lemma 14: number of pairs $`\le C𝒟^2\cdot𝒟\cdot𝒟^2\cdot(1+\log)`$; factors of $`P`$ in $`s`$ alone are put into $`I_{exc}`$. The last statement needs only $`P_0`$ irreducible with $`\deg_wP_0\ge1`$ and $`P_0(s,\xi(s))=0`$: if $`P_0\nmid F`$, $`\mathrm{Res}_w(P_0,F)\ne0`$ has degree $`\le(𝒟+𝒟')^2`$. The constants do not depend on the coefficients of $`P`$; this is essential later. ✓

**Lemma 14b.** I re-derived the recursion from $`\frac d{ds}\big(V W^{-2r}B^{-r-1}\big)=\frac1W\big(ℒV\,W^{-2r}B^{-r-1}-2rVW^{-2r-1}ℒW\,B^{-r-1}-(r+1)VW^{-2r}B^{-r-2}ℒB\big)`$; it agrees with the text. The number of removed points is $`\le C(\bar r,\bar m)𝒟^2`$. The case $`\phi_i\mp B_0\equiv0`$ or $`\phi_i^{(r)}\equiv0`$ is allowed. On the dyadic pieces $`\mathrm{dist}(\cdot,\partial I_2)\ge|J|\ge t_0/4`$. The constant depends on $`\bar r,\bar m`$ only: not on the branch, not on the coefficients of $`P_0,A_i,B_i`$, not on $`𝒟`$. Multiple zeros cause no problem since only the number of distinct zeros is used. ✓

**Lemma 15Z.** ✓ Second proof: the $`i`$-th column is $`\sum_b\theta_{ib}\,𝒞_{\cdot b}(s_i)=\sum_{r<n_0}\sigma_i^r\sum_b\theta_{ib}c_{\cdot br}+O(\varrho^{n_0})`$. For every $`r`$ the vectors $`\sum_b\theta_{ib}c_{\cdot br}`$ lie in one space of dimension $`\le p`$. So in the exterior product of the $`n_0`$ columns every order $`r`$ can be used at most $`p`$ times, and the smallest total order is $`0\cdot p+1\cdot p+\dots=𝒢`$. The lower bound $`𝒢\ge n_0(\frac{n_0}{2p}-1)`$ follows from $`\lfloor i/p\rfloor\ge\frac{i-p+1}p`$.

**Section 3.** The four conditions on $`D_*`$ depend on $`\varepsilon'`$ only. (3.1) holds for $`N`$ large, $`\lambda\ge e`$. (3.2) needs $`D`$-goodness only for the single set $`\Lambda''`$, and $`\frac D4\ge\frac D{10}`$. (3.3): $`D^{-3/4}|m-q'|\ge\frac14D^{1/4}\ge4+\log(8D)`$. The parameters are chosen in the order $`\varepsilon',\kappa,d_1,d_2=d_3,d`$; no constant is used before it is chosen. ✓

---

## 4. Second derivation of the most critical step

**Which step.** The most critical part of Sections 0–4 is the passage from one hypersurface to an algebraic relation between $`s_j`$ and $`X_j`$ (4.4–4.6): there one needs a second hypersurface which is independent of the first one with uniform control of all denominators, then a third one, and the contradiction with (K2). The author's route goes through the algebraic functions $`\nu_1,\nu_2`$ (resultants, the shift by $`\pm2\eta`$). Here is a complete proof by a different route. It uses the same lemmas (14, 14b, 15Z, 16Z), but it has no functions $`\nu_i`$, no $`\eta,\delta_2,C_6`$ and no resultants. It gives Proposition KZ with a larger value of $`d`$; since $`d`$ enters the rest of the note only through (D1), Lemma 13, the constant $`c_d`$ and (K2), this would be enough for all theorems.

**Constants.** $`\kappa=\varepsilon'/8`$, $`d_1=\lceil48/\kappa\rceil`$, $`d_2=\lceil100/\kappa\rceil`$, now $`d_3=\lceil8d_1d_2/\kappa\rceil`$, $`\bar n=\binom{d_3+4}4`$, $`C_4=8C(\bar n)`$, $`C_3=\max(A+1,d_3\bar n+1)`$, and $`d^\sharp=d_2\binom{d_3+2}2+d_1d_2d_3`$ in place of $`d`$. Notation, 4.2, Lemma 16Z (for $`\deg B\le d^\sharp`$), $`\Psi`$, (4.6), (4.7) as in the note. For $`\Pi\inℝ[a]`$ write $`f_\Pi(t;s,w)=\Pi^*(Nt,s,w)`$; $`D_k=\binom{k+2}2`$; $`K=ℝ(s,w)`$.

**Lemma R.** *Let $`m\in\{0,1,2\}`$, let $`\Pi_1,\dots,\Pi_m\inℝ[a]`$ have degree $`\le d_2`$, let $`e_i'=\deg_tf_{\Pi_i}\ge1`$, and let $`\Pi_1,\Pi_2`$ be coprime if $`m=2`$. Let $`\sum_ie_i'\le k\le d_3`$ and*
```math
p=D_k\ (m=0),\qquad p=D_k-D_{k-e_1'}\ (m=1),\qquad p=e_1'e_2'\ (m=2).
```
*Let $`𝔐\subset𝔑_1`$ and $`\Pi_i(a_j)=0`$ for $`j\in𝔐`$, $`i\le m`$. There is $`𝔐'\subset𝔐`$ with $`|𝔐|\le𝒟^5(1+N^\kappa|𝔐'|)`$ such that $`\det(\mu_{\alpha^{(i)}}(a_{j_l}))_{i,l\le n_0}=0`$ for all $`j_1,\dots,j_{n_0}\in𝔐'`$, whenever $`n_0\le\bar n`$, $`|\alpha^{(i)}|_1\le k`$ and $`\kappa\sum_{i<n_0}\lfloor i/p\rfloor\ge kn_0+1`$.*

*Proof.* For $`m=0`$ divide $`I'`$ and argue as in 4.3. Let $`m\ge1`$. Let $`𝐌`$ be the matrix over $`ℝ[s,w]`$ whose rows are the coefficient vectors (columns: $`|𝖻|_1\le k`$) of all $`t^{𝖻_1}f_{\Pi_i}`$, $`|𝖻_1|_1\le k-e_i'`$, $`i\le m`$.

*(1) $`\mathrm{rank}_K\,𝐌=r:=D_k-p`$.* For $`m=1`$ multiplication by $`f_{\Pi_1}\ne0`$ is injective. For $`m=2`$, $`f_{\Pi_1},f_{\Pi_2}`$ are coprime in $`ℝ[t,s,w]`$, hence in $`K[t]`$ (Gauss). Their homogenizations $`𝖥_1,𝖥_2\in K[T_0,T_1,T_2]`$ have the exact degrees $`e_1',e_2'`$ and are not divisible by $`T_0`$, so they are coprime and form a regular sequence. The Koszul complex gives
```math
\dim_K\big(K[T]/(𝖥_1,𝖥_2)\big)_k=D_k-D_{k-e_1'}-D_{k-e_2'}+D_{k-e_1'-e_2'}=e_1'e_2'\qquad(k\ge e_1'+e_2'),
```
and putting $`T_0=1`$ identifies $`(𝖥_1,𝖥_2)_k`$ with the row space of $`𝐌`$.

*(2) Uniform denominators.* The $`r\times r`$ minors of $`𝐌`$ are polynomials in $`(s,w)`$ of degree $`\le rd_2\le d^\sharp`$. Let $`\mu>0`$ be the largest modulus of a coefficient of all of them, attained in the minor $`𝗆_0`$. By Lemma 16Z with $`B=𝗆_0/\mu`$ we have $`|𝗆_0(s_j,X_j)|>\delta_1\mu`$ for all but $`𝒟^3`$ of the $`j\in𝔐`$. For these $`j`$ choose rows and columns $`(𝖱,ℐ)`$ for which $`|𝗆_{𝖱,ℐ}(s_j,X_j)|`$ is maximal; by the pigeonhole principle we may fix $`(𝖱,ℐ)`$ and lose a constant factor. Since $`\sum_{𝖻}𝐌_{\varrho𝖻}(s_j,X_j)t_j^{𝖻}=0`$ for every row $`\varrho`$, Cramer's rule gives
```math
t_j^{𝖻}=\sum_{𝖻'\notinℐ}r_{𝖻𝖻'}(s_j,X_j)\,t_j^{𝖻'}\quad(𝖻\inℐ),\qquad r_{𝖻𝖻'}=\pm\frac{𝗆_{𝖱,(ℐ\setminus𝖻)\cup𝖻'}}{𝗆_{𝖱,ℐ}},\qquad|r_{𝖻𝖻'}(s_j,X_j)|\le1,
```
with $`\#ℐ^c=D_k-r=p`$. All minors have coefficients $`\le\mu`$, so replacing $`X_j`$ by $`\xi(s_j)`$ changes them by $`\le C\mu\delta`$ and the $`r_{𝖻𝖻'}`$ by $`\le C\delta/\delta_1\le CN^{-C_3}`$.

*(3)* Now argue as in the note after (4.11): Lemma 14b for the functions $`r_{𝖻𝖻'}(s,\xi(s))`$ with $`B_0=2`$, an interval $`J`$, a subinterval of length $`\le|J|N^{-\kappa}`$. Then $`\mu_\alpha(a_j)=\sum_{𝖻'\notinℐ}𝒞_{\alpha𝖻'}(s_j)t_j^{𝖻'}+O(N^{k-C_3})`$ with $`p`$ functions $`𝒞_{\alpha𝖻'}`$, $`|𝒞_{\alpha𝖻'}^{(q)}|\le CN^{|\alpha|_1}|J|^{-q}`$, and by Lemma 15Z the determinant is an integer of modulus $`\le CN^{kn_0-\kappa𝒢}+CN^{kn_0-C_3}\le CN^{-1}<1`$. The losses are $`𝒟^3`$ (Lemma 16Z), $`C`$, $`C𝒟^2\log N`$ and $`2N^\kappa`$. $`\square`$

**Proof of Proposition KZ (with $`d^\sharp`$) from Lemma R.**

*Step 1* ($`m=0`$, $`k=d_1`$, all monomials): $`\kappa𝒢\ge2d_1n_1`$ as in Claim 1. This gives $`\Pi_1`$, irreducible over $`ℚ`$, of degree $`\le d_1`$, vanishing at $`a_j`$ for a subset of proportion $`\ge1/d_1`$. If $`f_{\Pi_1}`$ does not contain $`t`$, it is a nonzero polynomial in $`(s,w)`$ that vanishes at the points $`(s_j,X_j)`$, and Lemma 16Z ends the proof.

*Step 2* ($`m=1`$, $`k=d_2`$, the monomials $`𝒜`$ of 4.4): $`p=D_{d_2}-D_{d_2-e_1'}\le p_2`$, because $`e_1'\le e_1`$; so $`\kappa𝒢\ge2d_2n_2`$ as in Claim 2. This gives $`\Pi_2`$, $`\deg\Pi_2\le d_2`$, not divisible by $`\Pi_1`$, hence coprime to $`\Pi_1`$. If $`f_{\Pi_2}`$ does not contain $`t`$, finish by Lemma 16Z.

*Step 3.* A component $`W`$ of $`\{\Pi_1=\Pi_2=0\}`$ (dimension 2, at most $`d_1d_2`$ of them) contains $`a_j`$ for a proportion $`\ge1/(d_1d_2)`$ of the remaining $`j`$. Apply Lemma R with $`m=2`$, $`k=d_3`$ to monomials $`𝒜_3`$ which form a basis of the polynomials of degree $`\le d_3`$ restricted to $`W`$; $`n_3=\#𝒜_3\ge\binom{d_3+2}2\ge\frac{d_3^2}2`$, $`p=e_1'e_2'\le d_1d_2`$:
```math
\kappa𝒢\ge n_3\Big(\frac{\kappa d_3^2}{4d_1d_2}-\kappa\Big)\ge n_3(2d_3-1)\ge d_3n_3+1 .
```
This gives $`\Pi_3`$ of degree $`\le d_3`$, vanishing at the remaining $`a_j`$, not identically zero on $`W`$.

*Step 4.* $`W\cap\{\Pi_3=0\}`$ has dimension $`\le1`$ and degree $`\le d_1d_2d_3`$; its image under $`(s,w)`$ lies in a curve $`B_3=0`$ of degree $`\le d_1d_2d_3\le d^\sharp`$; Lemma 16Z leaves at most $`𝒟^3`$ points. In total $`|𝔑|\le N^{3\kappa}𝒟^C\le N^{\varepsilon'/2}`$. $`\square`$

This is a full second proof of the counting proposition. It also shows directly how the number of parameters drops: $`p\sim k^2/2`$, then $`p\sim e_1k`$, then $`p\le e_1e_2`$, against $`n\sim k^4/24`$, $`e_1k^3/6`$, and at least $`k^2/2`$ monomials.

**Second derivation of the relations $`R_i`$ in 4.5.** $`\{\Pi_1=\Pi_2=0\}`$ is empty or of pure dimension 2, with degree $`\le d_1d_2`$. Let $`W`$ be a component and $`W'`$ the closure of its image under $`\Psi(u_1,u_2,s,w)\mapsto(u_i,s,w)\inℂ^3`$; $`\dim W'\ge1`$, because the fibres of this map are lines. If $`\dim W'=2`$, the preimage of a generic line is an affine plane which meets $`W`$ in finitely many, so in at most $`\deg W`$ points; hence $`\deg W'\le\deg W`$. If $`\dim W'=1`$, the preimage of a generic plane is a hyperplane whose intersection with $`W`$ contains at least $`\deg W'`$ lines; so $`\deg W'\le\deg W`$ by (F1), and $`W'`$ lies on a cylinder of degree $`\le\deg W'`$ over a generic plane projection of $`W'`$. So the image of $`\{\Pi_1=\Pi_2=0\}`$ lies in the zero set of a nonzero polynomial of degree $`\le d_1d_2`$, and its real or its imaginary part is a nonzero $`R_i\inℝ[u_i,s,w]`$ with $`R_i(j_i,s_j,X_j)=0`$. It exists in every case, also when one of the polynomials does not contain $`u_{3-i}`$. This confirms the case distinction in the text.

---

## 5. Proposition KZ: single points

**Statement.** $`C_3`$ is built from $`A,d_1,d_2,d_3,\bar n`$ only; $`N_3`$ from $`\varepsilon,A,c_\omega`$ (through $`\log(1/t_0)\le C\log N`$). The order is $`\varepsilon'\to\kappa\to d_1\to d_2=d_3\to d\to\bar n\to(C_4,h,C_6)\to C_3`$. No circle: (K2) contains $`C_4`$ and $`d`$, which are fixed before $`C_3,\delta,\delta_1,P`$. The coefficients of $`P`$ do not enter.

**4.2.** $`𝔑\to𝔑_1`$: every value of $`s_j`$ occurs for at most $`\deg P`$ indices; here $`P(s_j,\cdot)\not\equiv0`$ and the separation of the $`X_j`$ are used. In $`𝔑_1`$ the $`s_j`$ are different and $`2t_0`$-separated. ✓ (4.3), (4.4).

**Lemma 16Z.** The level set has at most $`2(𝒟+d)^2+1`$ components. An interval with two different $`s_j`$ has length $`\ge2t_0`$, and there $`|\xi'|\le2C(\bar n)/|I'|\le8C(\bar n)/t_0=C_4/t_0`$. ✓ The lemma is also correct for constant $`B`$ and for $`\delta_1\ge\frac12`$ (then (K2) excludes all long branches).

**Claims 1–3, exponents** (also checked in exact arithmetic for $`\varepsilon'=\frac1{120},\frac1{121},\frac1{137},\frac1{200},\frac1{1000}`$ and all $`e_1\le d_1`$):

| | number of monomials / parameters | needed | available |
|---|---|---|---|
| Claim 1 | $`\frac{n_1}{2p_1}=\frac{(d_1+3)(d_1+4)}{24}`$ | $`\kappa𝒢>d_1n_1`$ | $`\kappa\frac{d_1^2}{24}n_1\ge2d_1n_1`$ |
| Claim 2 | $`\frac{n_2}{2p_2}\ge\frac{d_2^2}{48}`$, since $`d_2-e_1+1\ge\frac{d_2}2`$ | $`\kappa𝒢>d_2n_2`$ | $`(\frac{100}{48}d_2-1)n_2\ge2d_2n_2`$ |
| Claim 3 | $`\frac{n_3-1}2\ge\frac{d_3^2+3d_3}4`$ | $`\kappa𝒢>d_3n_3`$ | $`25d_3n_3`$ |

Precision: Claim 1 needs $`C_3\ge d_1n_1+1`$; Claim 2 needs $`C_3\ge𝖽+1`$ and $`C_3\ge d_2n_2+1`$; 4.5 needs $`C_3\ge2h+2+hC_6`$; Claim 3 needs $`C_6\ge d_3n_3+1`$. All hold.

**Why the hypersurfaces are independent.** $`\Pi_2`$ is a combination of monomials whose classes form a basis modulo $`\Pi_1`$, so $`\Pi_1\nmid\Pi_2`$; $`\Pi_1`$ is irreducible over $`ℚ`$, so the two are coprime over $`ℚ`$ and (linear algebra) over $`ℂ`$. Hence $`\Pi_2`$ vanishes on none of the complex components of $`\{\Pi_1=0\}`$. $`\Pi_3`$ is a combination of monomials which are linearly independent on the chosen component $`W`$, so $`\Pi_3|_W\not\equiv0`$; other components play no role, because $`W`$ is fixed before $`\Pi_3`$ is constructed.

**Heights.** The $`\Pi_i`$ may have integer coefficients as large as a power of $`N`$. This is harmless. Wherever a lower bound is needed, a real multiple with maximal coefficient $`1`$ is taken and Lemma 16Z is applied to *one* coefficient; $`c_3`$ is a minimum over the compact set of normalized coefficient vectors and depends on $`e_1,d_2`$ only. The relations at $`(s_j,X_j)`$ are exact, and they are used at $`X_j`$, not at $`\xi(s_j)`$; the transfer to $`\xi(s_j)`$ costs $`C\delta\delta_1^{-𝖽}\le CN^{-C_3}`$.

**4.5.** $`|F_j^{(i)}(j_i)|\le\eta`$, one coefficient is $`\ge\frac12\delta_1`$. If $`|F^{(i)}_j|<2\eta`$ on $`[j_i,j_i+\delta_2]`$, all coefficients are $`\le C\eta\delta_2^{-h}(1+N)^h\le CN^{-1}\delta_1`$, a contradiction. So the value $`\pm2\eta`$ is taken, and $`u_j^{(i)}`$ is an *exact* zero of $`G_+G_-(s_j,\cdot)`$. $`G_\pm\not\equiv0`$: otherwise $`R_i(u,s,\xi(s))\equiv\pm2\eta`$ and all coefficients would be $`\le2\eta<\frac12\delta_1`$. $`\deg P^{(i)}\le𝒟^3`$. Lemma 14 is applied twice, each time on an interval of length $`\ge t_0`$. ✓

**4.6.** $`\dim W=2`$ gives two algebraically independent coordinate functions, so $`n_3\ge\binom{d_3+2}2`$. The degree of the final polynomial is $`\le d_1d_2d_3\le\frac12d_2^3\le d`$. Its real or its imaginary part is a nonzero real polynomial. ✓ The collected losses are $`N^{3\kappa}𝒟^{57}`$. ✓

**Degenerate cases.**

* *$`j_2`$ constant*: impossible for two points of $`𝔑_1`$.
* *$`j_1`$ constant* ($`\Pi_1=a_1-c`$): the $`a_\gamma`$ are constants, and nothing is lost in 4.3 (for $`\delta_1<1`$); $`R_1=u_1-c`$, $`R_2=\pm\Pi_2^*(c,u_2,s,w)`$ or $`\Pi_2^*`$. All $`X_j`$ are equal; the final relation $`B_3`$ is divisible by $`w-X_j`$ as soon as more than $`\deg B_3`$ points are left, and Lemma 16Z applies to it as in the general case.
* *Components in a hyperplane*, e.g. $`a_1=a_3`$ and $`a_2-a_4=`$ const for $`\omega_1=\omega_2`$: the final relation is $`w-s=`$ const, excluded by (K2).
* *A relation without* $`u_1,u_2`$: then $`a_{\gamma_0}`$, resp. $`a_{i,k_i}`$, is this relation, and Lemma 16Z removes all points at once (see F1).
* *Multiple components*: degrees are those of sets; multiplicities do not occur. $`\Pi_1`$ irreducible over $`ℚ`$ may split over $`ℂ`$; (F1) is applied to each complex factor.
* *Fewer than $`n_i`$ points*: the determinants vanish trivially, and the linear algebra is the same.

**Use of (T).** Only $`\|k\omega_1\|`$ and $`\|k\omega_2\|`$ separately, in (4.1). No linear combination $`k_1\omega_1+k_2\omega_2`$ occurs, and no independence is used. So $`\omega_1=\omega_2`$ and $`\omega_2=2\omega_1`$ are covered. Joint relations between $`\omega_1,\omega_2`$ produce additional algebraic curves with many visits, and these are excluded by (K2), not by arithmetic.

---

## 6. The hypotheses of KZ at its two uses

**Lemma 9Z (Section 5).** $`\delta=3M(3C_R\delta_0)^{1/M}=CN^{-C_3(A_2+1)-1}\le N^{-C_3(A_2+1)}=(\delta_1/N)^{C_3}`$. $`\deg P\le C\log N\le𝒟`$. (K1): $`P(s,X)\le0`$, and at most $`M`$ intervals of total length $`\le2M(3C_R\delta_0)^{1/M}<\delta`$ are excluded in $`[X,X+\delta]`$, so $`P(s,\cdot)`$ is positive somewhere there; in particular $`P(s,\cdot)\not\equiv0`$. (K2): on an interval of length $`\ell=\eta_1t_0/C_4\le t_0`$ one has $`|\xi(y)-x_0|\le\eta_1`$, $`\|B\|_{z_0}\ge c`$ as $`|z_0|\le3`$, and Lemma 13 gives $`cN^{-A}\le\ell\le C(\delta_1)^{1/r_1}=CN^{-A-1}`$. $`C_*`$ is chosen after $`C_3,C_4,r_1,\eta_1,M`$. ✓

**Section 9.** $`0<\delta_1\le1`$, and $`\frac12D^\sigma\ge\frac12q^{5.5}\ge C_3(2q^3+q)`$, so $`\delta\le(\delta_1/N)^{C_3}`$. $`\deg P\le CD^8\log\lambda\le C(\log N)^{49}\le𝒟`$; here $`\log\lambda\le\frac1{a'}\log N`$ is used. $`𝔅_{\Lambda''}`$ is $`ℤ^2`$-invariant. (K1), including $`P(s,\cdot)\not\equiv0`$ for *every* $`s`$, follows from (9.2) and (9.3), since the bad set in $`x`$ has measure $`<\delta`$. (K2): the triple is a $`q`$-datum: $`\ell_1\le t_0`$, $`\ell_1\ge\lambda^{-q}`$ from $`(2A+2)\log N\le\frac q2`$, $`|x-x_0|\le\ell_1C_4/t_0\le\lambda^{-q^{1/3}}`$, $`C\delta_1\le\lambda^{-q^3}`$. The number of regions $`2^{D^{8\varepsilon'}}\le2^{C(\log N)^{2/5}}`$ is $`\le N^{\varepsilon'/2}`$. ✓

**Lemmas of Section 1 at their uses.** Lemma L with $`g=2D`$ for $`\Lambda'\setminus V`$ (a union of small cells) and with $`g=g_N\ge2D`$, $`\ge2D_2`$, $`g_b\ge2b'`$ for $`\Lambda'`$; always $`D\ge D_*`$. Lemma 2Z with $`\ell=g_N`$ (resp. $`g_b`$, $`D=1`$), $`h=2N^\beta`$: $`\vartheta\le4N^{-2\varepsilon'}<\gamma'`$, $`𝒮+D+2h\le CN^{1-3\varepsilon'}`$; $`\{\mathrm{dist}(\cdot,V)<D\}\subset\bigcup U_i`$ by Lemma L′. Lemma 3Z(d) with $`g=1`$ and $`g\le\lambda^D`$. All hypotheses hold.

---

## 7. Attempts to break Proposition KZ

1. **$`\omega_1=\omega_2`$, line $`x=y+c`$; $`\omega_2=2\omega_1`$, line $`y=2x+c`$.** If the start point lies on the line, there are $`N+1`$ visits in both cases ($`j_1=j_2`$). The curves are algebraic, (K2) fails with $`\deg B=1`$. Consistent.
2. **Curves invariant under a translation by an orbit vector $`(k_1\omega_1,k_2\omega_2)`$, $`(k_1,k_2)\ne0`$.** The closure of the multiples of this vector in $`𝕋^2`$ is a closed subgroup of positive dimension; so an invariant closed curve is a union of closed lines with rational direction. For a line which is a graph $`x=as+b`$, (K2) fails with $`\deg B=1`$. A line $`y=`$ const violates (K1), because $`P(s,\cdot)\ne0`$ has at most $`𝒟`$ zeros. Consistent.
3. **Flat points.** $`x=c+(s-s_0)^k`$, or $`x=c+\exp(-1/(s-s_0)^2)`$ with an approximating $`P`$. Near $`s_0`$ the curve is $`2\delta_1`$-close to the line $`x=c`$ on an interval of length about $`2(2\delta_1)^{1/k}`$, resp. $`2(\log\frac1{2\delta_1})^{-1/2}`$. If this is $`\ge2t_0`$, (K2) fails with $`B=w-c`$; if not, this interval contains at most one $`s_j`$. A piece on which $`x\approx c`$ is really visited many times (test 8.7: $`X_j`$ depends on $`j_1`$ only, so one suitable $`j_1`$ serves for all $`j_2`$ with $`s_j`$ in this piece), so (K2) cannot be omitted there. In the same way $`x=\sin s`$ with $`\omega_1=\omega_2`$, $`z=0`$ has a contact of order three with the invariant line $`x=s`$ and about $`1.8N^{1/3}`$ visits at distance $`N^{-2}`$ (57 for $`N=30000`$); (K2) fails at this distance with $`B=w-s`$, because the contact interval, of length about $`N^{-2/3}`$, is longer than $`2t_0`$.
4. **Algebraic curves of moderate degree (Remark 3).** For $`\omega_1=\omega_2=\sqrt2-1`$, $`z=0`$ the curve $`x\equiv-s^2`$ is visited $`cN^{1/2}`$ times. I followed the proof on this example. The points satisfy $`a_1=2a_3^2+2a_3a_4`$ and $`a_2=a_3^2+a_4^2-1`$, so $`W`$ is a surface; if these two equations are taken as $`\Pi_1,\Pi_2`$, eliminating $`u_1`$ gives $`R_2=(\omega^2+2\omega-1)u_2^2+1-s^2-w=1-s^2-w`$, because $`\omega^2+2\omega=1`$. So $`R_2`$ is the algebraic relation itself, $`𝔑_7=\emptyset`$, and Lemma 16Z gives the contradiction with (K2) for $`d\ge2`$. The degenerate branch of 4.5 is exactly the one that handles this case.
5. **The bound for $`\deg P`$ cannot be omitted.** Choose $`N^c`$ orbit points $`(X_i,s_i)\in[0,1)^2`$ with different $`s_i`$, $`0<r<t_0`$, $`𝔅=\bigcup_i((X_i,s_i)+ℤ^2)`$ and $`P=\prod_i\big((w-X_i-r)^2+(s-s_i)^2-r^2\big)`$ (one small circle through each point). (K1) holds with $`X''=X`$, as $`P(s,\cdot)`$ has the leading coefficient $`1`$. (K2) is empty: for $`s\notin\bigcup_i[s_i-r,s_i+r]`$ there are no real zeros, these intervals are disjoint by (4.1), and each has length $`2r<2t_0`$. There are at least $`N^c`$ visits. But $`\deg P=2N^c>𝒟`$. In the proof the bound for $`\deg P`$ enters through Lemmas 14 and 14b, (4.3) and Lemma 16Z. Consistent.
6. **$`P(s,\cdot)\equiv0`$ for one $`s`$.** Remark 2 is correct: there are $`N+1`$ visits.
7. **$`\delta_1`$ near $`1`$.** For $`\delta_1\ge\frac12`$, (K2) with $`B=1`$ excludes every branch on an interval of length $`\ge2t_0`$; then the count is polylogarithmic. Consistent.

None of these contradicts the proposition.

---

## 8. Tests (evidence only, not part of any proof)

The programs and a log are in `checks/part-3-audit-a`.

1. **Lemma L** (`test_L_exh.cpp`, `test_L.cpp`). One coordinate, exhaustive: all $`D\le26`$, all $`g`$ with $`8g\le D`$, all grids with gaps in $`[g,2g]`$, all positions of the cut (13.7 million cases). Two coordinates, exhaustive for $`D=8,9,10`$, $`g=1`$: all grids, all 15 nonempty configurations of the four quadrants at a corner (missing quadrants are the edge of the big box), all $`m`$ at distance $`\le D`$ from the corner (497000 cases). Random: $`D\le33`$, 1.2 million positions, also near edges and corners. No failure of $`Q=w+\Lambda''`$, $`m\in Q`$, $`|\partial_\Lambda Q|\le4D`$, $`|m-q|\ge\frac D4`$.
2. **Lemma L′** (same programs). Exhaustive for $`g=2`$, up to $`3\times3`$ cells, all $`\Lambda'`$, all one-point $`V`$, and all two-point $`V`$ for $`2\times2`$ cells (611000 cases); 60000 random cases. No failure; the largest value of $`\sum(\mathrm{diam}\,U_i+2)/(Kg)`$ was 12 (bound 36).
3. **Lemma 2Z** (`test_2Z_count.py`). Random operators on long boxes with up to three resonant sites and holes; 58 of 60 satisfied $`\vartheta<\gamma'`$ and were used (37 of them with $`V\ne\emptyset`$), 4.06 million pairs $`(m,n)`$, double precision, entries below the rounding level ignored: no violation. *The covering inequality* $`|m-n|\le g+𝒮+D`$ *in the proof* (`test_walk.py`): for 250 random configurations and 9000 pairs $`(m,n)`$ the smallest possible free length $`g`$ over all admissible walks was computed (Dijkstra); no violation, smallest slack $`2`$, so the inequality is nearly sharp. **Lemma 3Z** (`test_2Z_count.py`). 4000 random matrices, (a)–(d): no violation.
4. **Lemma 14b** (`test_14b.py`). The recursion agrees with numerical derivatives up to $`r=4`$ on a cubic and on a quartic branch (more than 50 digits).
5. **Lemma 15Z** (`test_15Z.py`). For random data the determinant has exactly the order $`\varrho^{𝒢}`$ for $`(n_0,p)=(4,1),(6,2),(7,3),(9,3),(10,4),(8,2)`$. **Claim 2** (`test_claims.py`, with a consistent choice of the branch) with $`(e_1,d_2)=(1,1),(1,2),(2,2),(1,3),(2,3)`$ in 700 digits: observed orders $`3,18,21,63,81`$, all $`\ge𝒢=2,12,13,40,50`$. **Lemma R, $`m=2`$** (`test_claims3.py`), $`(e_1',e_2')=(1,2)`$, $`k=1,2,3`$: observed $`6,28,60\ge𝒢=2,16,56`$.
6. **Rank formula** $`D_k-e_1'e_2'`$ in Lemma R (`test_rank.py`): checked modulo a prime for random $`\Pi_1,\Pi_2`$ up to degrees $`(3,3)`$ and for three structured surfaces.
7. **Visits** (`test_visits.py`). Eight curves, four frequency pairs (among them $`\omega_1=\omega_2`$ and $`\omega_2=2\omega_1`$), $`N=3000`$ and $`30000`$, 201 start points: for $`x=\frac12+0.3\sin2\pi s`$ and $`x=e^s-1`$ at most 10 visits at distance $`N^{-2}`$ and at most 3 at $`N^{-2.5}`$, without growth in $`N`$; invariant lines $`\sim N`$; the curve $`x=-s^2`$ for $`\omega_1=\omega_2`$ about 40 and 119; flat curves many. All consistent with KZ and with Remark 3.
8. **Remark 3** (`test_remark3.py`) in exact arithmetic in $`ℤ[\sqrt2]`$ for $`k=2,\dots,6`$, $`N=10^4,10^6`$: every predicted visit is exact, the number of visits grows like $`N^{1/k}`$.
9. **Exponents** (`test_exponents.py`): exact integers and fractions, for the inequalities of Section 5 and for those of Section 4; the inequalities (1.2) for all $`D\le20000`$.

---

## 9. What I did not check

* Sections 5–9 beyond the points listed in Section 6. In particular I give no verdict on Lemmas 9Z–12Z as a whole and on Propositions AZ–EZ. The verdict on the three main results in Section 1 is conditional on them.
* The claims about the literature and about novelty in Section 11.
* [R1] and [R2] beyond the quoted lemmas and Proposition 1 of [R2].

**Conclusion.** Sections 0 to 4 are correct. Proposition KZ is true as stated, its proof is complete, and its hypotheses are verified at both places where it is used. A second proof of its critical part by a different elimination gives the same result (with a larger value of $`d`$).
