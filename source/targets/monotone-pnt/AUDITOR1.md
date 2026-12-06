# monotone-pnt: AUDITOR1. Hostile audit of Theorem A$'$ (unconditional) and Theorem A (conditional on [B14, Prop. 2])

Role: hostile auditor 1. Author of record: Paata Ivanisvili. Written 2026-12-05 (PT).
Read: `PROTOCOL.md`, `NOTE.md` (locked), `CONSTRUCTOR.md`, `ALT.md`, `KILLER.md` and `STATUS.md` (context), and the arXiv
TeX of [B14] (`/agent/work/arxiv/txt/1211.6760v1.txt`).
Own script: `code/auditor1/audit1_checks.py`, written from scratch with no code shared with the constructor, alt or killer
scripts. Its outputs are `code/auditor1/out_exact.txt`, `out_lambda.txt` and `out_sieve.txt`. Reruns of the provided scripts are
in `code/auditor1/rerun_*.txt`. Line numbers refer to `CONSTRUCTOR.md` and `ALT.md` as they stand at the time of this audit.
Notation is that of `CONSTRUCTOR.md` §1.

---------------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem A$'$** (CONSTRUCTOR §7, unconditional reduction), together with everything it uses: Lemmas 3.1-3.2, 4.1, 5.1, 6.1, B, C1, C2, D, E, Proposition C | **VALID** |
| **Theorem A** (CONSTRUCTOR §8, conditional on [B14, Prop. 2]) | **VALID** as the implication "Prop. 2 $\Rightarrow$ Theorem A". The CONDITIONAL tag and the stated dependence on Prop. 2 are honest. |
| CONSTRUCTOR Corollary 7.2 (under (W)) and Corollaries 9.1-9.4 (conditional) | VALID |
| ALT Lemmas 2.1-2.6, 4.1-4.3, 5.1, 5.2, 7.2, 7.3; Theorems 1, 2, 3, W; the optimality remark | VALID |
| ALT Theorem A, Theorems U and K, Corollaries A1-A3 and C (conditional on Prop. 2) | VALID (conditional). One wording fix is needed in A3. |

- **Fatal issues:** none.
- **Serious issues:** none.
- **Minor issues:** eight, listed in §2. All are editorial or citation-level. None changes the statement of Theorem A$'$ or of Theorem A, and none
  affects a proof step that the theorems rely on.

What these verdicts do **not** say:
- Theorem A is **not** PROVED. [B14, Prop. 2] has only a sketch in arXiv v1. That sketch consists of Lemma 1, which "summarizes §1, 2, 3 from
  [B2]", and the bound (2.28), justified by "Some adjustments of this rather tedious argument". Pages 299-307 of the journal version
  were not accessible to this auditor either.
- Under PROTOCOL, Theorem A$'$ still needs the independent blind reconstruction before it can be tagged PROVED.

---------------------------------------------------------------------------------------------------------------------

## 1. Duty-by-duty audit

### (1) The reverse comparison (S2) and its use

**Lemma 3.2 (CONSTRUCTOR 326-333): re-derived, correct.**
- For monotone $f$, every $j$ with $x_j=0$ gives $f(x+2^j)\ge f(x)$, so $Df\ge(n-|x|)f$.
- Adjointness comes from the bijection $(y,j)\leftrightarrow(y-2^j,j)$. Since $g\ge0$, this gives $\langle Ug,f\rangle=\langle g,Df\rangle\ge\mathbb E[g(n-|x|)f]$.
- The monotonicity directions are correct.
- Exact check X5 (random $f\in\mathcal M_n$, random integer $g\ge0$, $n=6,8,10$) passes. As a sensitivity test, S1 and S2 are both
  violated, as they should be, for down-sets of the odd subcube.

**Upper bound in §7 (CONSTRUCTOR 438-444): correct.**
- *Dropped set.* The dropped terms $\Lambda(n-|x|)f$ on $\{|x|\ge n/2+t\}$ are nonnegative. On the complement, $n-|x|>n/2-t$.
- *Exceptional mass.* $(\frac n2-t)\mathbb E[\Lambda f\mathbf 1_{|x|\ge n/2+t}]\le\frac n2\cdot n\log2\cdot n^{-4}$, since
  $t=\sqrt{2n\log n}$ gives $e^{-2t^2/n}=n^{-4}$ (Lemma E(i)).
- *Division by $n/2-t$.* The right side is first replaced by $Y'=|a-1|n\mu+2t\mu+\frac{aI}2+R+\frac{\log2}{2n^2}\ge0$, by
  dropping $-2a\mu\le0$ and replacing $a-1$ with $|a-1|$. Dividing by $\frac n2-t\ge\frac n4$ is then legitimate.
- *The bound $t\le n/4$.* This is equivalent to $32\log n\le n$, which holds at $n=170$ ($32\log170=164.3$) and beyond.

**Lower bound: correct.**
- (S1) plus Hoeffding, with exceptional term $\le n\cdot n\log2\cdot n^{-4}$.
- The division is by $\frac n2+t\ge\frac n2$, applied to a nonnegative quantity $Y''$.
- This gives the factor $\frac2n$, which is dominated by the $\frac4n$ of the upper bound.

**Final terms: correct.**
- $\frac4nR=4\sqrt{(\beta^2+\eta)\mu}+\frac{2\nu_n}n\sqrt{I/(m+1)}$
- $\frac4n\cdot2t\mu=8\sqrt{2\log n/n}\,\mu$
- $\frac4n\cdot\frac{aI}2=\frac{2aI}n$
- $\frac4n\cdot\frac{\log2}{2n^2}=\frac{2\log2}{n^3}$

**NUMERICAL (true $\Lambda$; $n=16,18,20$; 30 functions in $\mathcal M_n$; $m\in\{2,3,4,6,8\}$; 9 values of $t\in(0,n/2)$).**
- The 30 functions include up-closures of the primes at a fixed level, killer's $B_L$, thresholds, $x_0$, an interval, a subcube, and random up-sets.
- (7.1) holds; the largest value of (lhs − rhs)/R is −0.96.
- Both Hoeffding-split inequalities hold.
- The two-sided bound
  $-\frac{Y+n^2\log2\,e^{-2t^2/n}}{n/2+t}\le\langle\Lambda,f\rangle-2\mu\le\frac{Y}{n/2-t}+n\log2\,e^{-2t^2/n}$, where
  $Y=|a-1|n\mu+2t\mu+\frac{aI}2+R$, holds in every case (`out_lambda.txt`).

### (2) Walsh identities, degree-$\le2$ structure, main terms

**Lemma 4.1 (CONSTRUCTOR 339-351): re-derived, correct.**
- $Uw_S=(\frac n2-|S|)w_S-\frac12\sum_{j\notin S}w_{S\cup j}+\frac12\sum_{j\in S}w_{S\setminus j}$.
- $Dw_S$ is the same with the last two signs reversed.
- The coefficients $\widehat{Dg}$ and $\widehat{Ug}$ then follow by adjointness.
- Exact checks pass: X1 (brute-force Walsh sums in rational arithmetic, $n=5,6,7$) and X3 (integer Walsh-Hadamard transform, $n=6,8,10$).

**Lemma 5.1.2-3 (closed forms and the table): re-derived, correct.**
- Exact check X4 covers all $S$ for $n=6,8,10$. The pairs $(\widehat{U\Lambda_0},\widehat{D\Lambda_0})$ are:
  - $a(\frac{n-1}2,\frac{n+1}2)$ at $\emptyset$;
  - $a(-\frac{n-1}2,-\frac{n-3}2)$ at $\{0\}$;
  - $a(-\frac12,\frac12)$ at $\{j\}$;
  - $a(\frac12,-\frac12)$ at $\{0,j\}$;
  - zero for every other $S$.
- So both shadows of $\Lambda_0$ have Walsh degree $\le2$.

**Lemma 5.1.4 (main terms): correct.**
- $\langle U\Lambda_0,f\rangle=2a(\mathbb E[|x|f]-\mu)$ and $\langle D\Lambda_0,f\rangle=2a(n\mu-\mathbb E[|x|f])$.
- With $\mathbb E[|x|f]=\frac n2\mu+\frac I4$ (D3, which uses $\mathrm{Inf}_0=2\mu$), these give $a((n-2)\mu+\frac I2)$ and $a(n\mu-\frac I2)$.
- Divided by $\frac n2$, they become $2\mu+\frac{I-4\mu}n$ and $2\mu-\frac In$. Both equal $2\mu$ up to $O(I/n)$, which is the source of
  the term $\frac{2aI}n$.
- Exact check X5 ("main") passes.

**Bourgain's typos confirmed.**
- In (3.8), "$=\tilde\Lambda(S)$" should be "$\hat\Lambda(S)$".
- In (3.9), $\frac{n-1}2$ should be $\frac{n+1}2$.
- "$\frac12\hat{\tilde\Lambda}(\phi)$" should be "$\frac12\hat\Lambda(\phi)$".

### (3) Proposition C (pair sieve)

**Reduction (CONSTRUCTOR 223-235): re-derived, correct.**
- For $j<k$ and $y_j=y_k=1$, set $z=y-2^j-2^k$, $u=z+2^j$ and $h=2^k-2^j$. Then $u+h=z+2^k<y<N$.
- The map $z\mapsto u$ is injective.
- The factor $2$ counts the ordered pairs $(j,k)$ and $(k,j)$.
- The $D$ case is analogous.
- Exact check X7 passes: $\|Ug\|_2^2=\text{diag}+\text{offdiag}$ and $\text{offdiag}\le\frac2N\sum_{j<k}T(j,k)$, for both $U$ and $D$.

**Diagonal, odd shifts and prime powers: correct.**
- *Diagonal.* It is at most $n\cdot n\log2\cdot a$.
- *Odd shifts.* One of $u,u+h$ is even, hence equal to $2^i$ with $1\le i\le n-1$ (recall $\Lambda(0)=0$), and this determines $u$. So
  $T(0,k)\le2(n-1)(n\log2)^2$. At $n=20$ the maximum of $T(0,k)$ is $89.3$, against the bound $7303$ (`out_sieve.txt`).
- *Prime powers.* At most $2(\sqrt N+nN^{1/3})$ values of $u$ are involved.

**Sieve input: verified (sources in §3).**
- [HR74, Thm 3.11] is uniform in even $h$, with an absolute $O$-constant.
- Bourgain's own citation [IK04, Thm 6.7] (restated as [BS07, Lemma 2.2]) gives
  $\le2^gg!\,\mathfrak S\,\frac Y{\log^gY}\big(1+O(\frac{\log\log Y+\log\log|E|}{\log Y})\big)$, with an implied constant depending
  only on $g$.
- For the pair $(n,n+h)$ we have $g=2$ and $E=h$. So this bound is uniform for $2\le|h|\le2^{n+1}$, and well beyond.
- Only $h<N=x$ occurs in Proposition C, and only $h<2N$ in [B14, (3.4)].
- Corollary C1 correctly passes from the asymptotic statement to all $x\ge2$, with constant $9>8C_{\rm tw}$ for $x\ge x_0$ and the
  trivial bound below $x_0$.

**Lemma C2 (Romanoff-type average): re-derived, correct.**
- (a) $g(m)=\sum_{d\mid m\text{ sqfree}}w(d)$. Verified exactly for $2^r-1$, $r\le30$.
- (b) $d\mid2^r-1\iff\ell(d)\mid r$. Verified for every $p\mid2^r-1$, $r\le30$.
- (c) $A(E)\le\prod_{p\mid Q_E}\frac{p-1}{p-2}$ with $k=\omega(Q_E)<E^2$. The product over $k$ odd primes is at most
  $C_3\log p_{k+1}$. The Abel summation is correct.
- NUMERICAL:
  - $\prod_{p\mid Q_E}\frac{p-1}{p-2}/\log(E+1)\in[1.59,1.85]$ for $E\le60$.
  - $\frac1R\sum_{r\le R}g(2^r-1)=1.916$ at $R=72$, by exact factorization. This is consistent with the constructor's $1.935$ at $R=2000$.
  - $\max_{r\le72}g(2^r-1)=4.23$, attained at $r=60$.

**Summation: correct.**
- $\sum_{1\le j<k<n}g(2^{k-j}-1)=\sum_{r=1}^{n-2}(n-1-r)g(2^r-1)\le Kn^2$.
- $\frac2N\big(2n^4+C_0Kn^2N+2n^4\sqrt N\big)\le2C_0Kn^2+1$ for $n\ge n_1$.

**Pair sums against the sieve: NUMERICAL ($n=20$, all $1\le j<k<n$).**
- $\#\{p\le N:p+h\text{ prime}\}/(8C_{\rm tw}g(h)N/\log^2N)\in[0.27,0.30]$, comfortably below 1.
- $T(j,k)/(Ng(h))\in[0.66,1.33]$.

**Remark C3: correct.**
- (3.4) per pair, "$\lesssim N$ uniformly", does not follow from the cited sieve, since [IK04, Thm 6.7] itself carries the singular series.
- ALT F1 and KILLER (per-pair sums $\approx2C_{\rm tw}g(h)$, up to $4.6$ at $k-j=12$) agree.

**ALT Lemmas 5.1 and 5.2 (with $F_3$, and the functionals $P$, $P_+$, $Q$): re-derived, correct.**
- For $g=\Lambda_{\rm odd}$, parity gives $R_g(h)=0$ for odd $h$.
- Also $\frac{p-1}{p-2}\le1+\frac3p$, and $F_3(2^d+1)\le F_3(2^{2d}-1)$.

### (4) Low/high split, Bshouty-Tamon, level of Prop. 2, border, $\hat E(\{0\})=\beta$

**Lemma D (D1-D3): re-derived, self-contained.**
- Bshouty-Tamon is therefore **not** load-bearing.
- The quotes in CONSTRUCTOR 258-267 were nonetheless checked against the paper itself (author copy of [BT96]):
  - Lemma 4.1, Theorem 4.3 (with the constant $1.062$), Theorem 4.4, Lemma 4.5 and Remark 5.1.2 match the paper.
  - The quoted fragment of Remark 5.1.2 is "in this case, $s_D(f)\le\sqrt n$, for any monotone Boolean function $f$".
- [B14, Prop. 1] is the consequence of Theorem 4.4 with Remark 5.1.2.

**Lemma 6.1 (CONSTRUCTOR 397-418): correct.**
- *High part.* Since $m\ge2$, every $S$ with $|S|>m$ has $|S|\ge3$, where $\widehat{U\Lambda_0}=0$, so $\widehat{UE}=\widehat{U\Lambda}$. Then
  apply Cauchy-Schwarz and (D1).
- *Low part.*
  - $|\frac n2-|S||\le\frac n2$.
  - The weights $(\frac n2,\frac12,\dots,\frac12)$ sum to $n$, so weighted Cauchy-Schwarz applies.
  - Each $T$ arises from at most $n$ pairs $(S,j)$, and $|T|\le m+1$.
  - $\sum_{|T|\le m+1}\hat E(T)^2=\hat E(\emptyset)^2+\hat E(\{0\})^2+\eta(m+1)=0+\beta^2+\eta(m+1)$.
- Exact check X6 passes (all $m$, $U$ and $D$, $n=6,8,10$).
- X6$'$ shows that the extra level $m+1$ is genuinely needed. For $E=w_T$ with $|T|=m+1$, the low-part sum is positive while the
  Walsh mass of $E$ at levels $\le m$ is zero.

**Level at which Prop. 2 is used: inside its range.**
- Theorem A takes $m+1=n_0(n)$, the largest integer $<n^{4/7}(\log n)^{-2}$. This is inside the range of (2.4).
- Bourgain's own (3.15) applies Prop. 2 to $\widehat{\tilde\Lambda}(S)$ with $|S|\le K\sqrt n$. Through (3.8) this involves level
  $K\sqrt n+1$, and $K<n^{1/14}(\log n)^{-2}$ allows $K\sqrt n+1$ to exceed $n^{4/7}(\log n)^{-2}$ by one level.
- Both write-ups avoid this overshoot.
- ALT also takes $m+1=\lceil X\rceil-1=n_0(n)$.

**$\hat E(\{0\})=\beta=2^{1-n}(n-1)\log2$: exact (Lemma B(ii)).**
- The only even $x$ with $\Lambda(x)\ne0$ are $2^k$, $1\le k\le n-1$.
- NUMERICAL: the closed form matches the computed $\hat\Lambda(\{0\})+a$ at $n=16,18,20$.

**ALT's version is also correct.** Theorem 1, Step 3 uses a three-term Cauchy-Schwarz with constant $\frac94$ and (H1) at level $m+1$.

### (5) Final assembly (CONSTRUCTOR 466-493)

**(8.1) holds.** $\sqrt\mu\le\sqrt{I/2}$ and $\mu\le\sqrt I/2$ follow from $I\ge2\mu$ and $\mu\le\frac12$.

**Case $n\ge n_*$, $\mu\ge n^{-5}$.** All six terms were re-checked.
- $m\ge X-2\ge X/2\ge3$ when $X:=n^{4/7}(\log n)^{-2}\ge6$; $X(n)=6$ at $n\approx1.28\cdot10^5$.
- Item 1 gives $2C_2\sqrt{I/m}\le2\sqrt2C_2\Theta$.
- Items 2-5 are each $\le\Theta$ under the stated threshold conditions.
- Item 6: $\Theta\ge\sqrt2n^{-39/14}\log n\ge2\log2\,n^{-3}$.

**Case $\mu<n^{-5}$.**
- Both $\langle\Lambda,f\rangle$ and $2\mu$ lie in $[0,n\log2\cdot\mu]$; this needs $n\log2\ge2$.
- Then $n\log2\cdot n^{-5/2}\sqrt{I/2}\le\Theta$.

**Case $n<n_*$.** $(n\log2+2)\mu\le(n\log2+2)\sqrt I/2\le C'\Theta$. Correct.

**Corollaries 9.1-9.4: re-derived.**
- For 9.1: $\mathrm{Inf}_j(fx_0)\le\mathrm{Inf}_j(f)$ for $j\ge1$, $\mathrm{Inf}_0\le1$, and the even part is $\le(n-1)\log2$.
- For 9.2: $\psi-\vartheta\le C\sqrt N\log N$, and the two cases $\mu\gtrless n^{-3}$ are handled correctly.
- For 9.3: Lemma L1 is used.

**Lemma L1.** NUMERICAL: $\max W^1/(\mu^2\log(1/\mu))=1.443=1/\log2$, attained by subcubes. This is below the proved constant $6$ and the
sharp constant $2$ (§3).

### (6) Does Theorem A need only the weak polynomial form of Prop. 2?

**Yes, up to the value of $C$.**
- Item 2 needs $4\sqrt{\mu(\beta^2+\eta)}\le\Theta$. By (8.1) this holds when $\beta^2+\eta(n_0(n))\le\frac18n^{-4/7}(\log n)^2$.
- $\beta$ is exponentially small unconditionally.
- If $\eta$ sits exactly at the (P2w) threshold, item 2 is $(1+o(1))\Theta$. So (P2w) gives Theorem A with $C$ replaced by $C+1$ for
  large $n$.
- The version on line 52, $\eta\le n^{-4/7}$, also suffices. Item 2 is then $\le2\sqrt2(1+o(1))\sqrt I\,n^{-2/7}$, which is
  $\le\Theta$ once $\log n\ge3$.

**(P2$_\theta$), $\frac12<\theta\le1$: re-checked.**
- Items 1 and 2 give $\sqrt I\,n^{-\theta/2}\log n$.
- Items 3 and 4 need $n^{-1/2}\sqrt{\log n}\le n^{-\theta/2}\log n$, which holds for $\theta\le1$.

**(W) gives an $o(1)$ error (Corollary 7.2).** Correct. ALT Theorem W is the same statement and is also correct.

### (7) Is the dependence on Prop. 2 honest?

**Same proposition: yes.**
- (P2) is equivalent to arXiv v1 (2.4). Because $\eta$ is monotone in $n_0$, the readings "for each sequence $n_0(n)$" and "uniformly in
  $n_0<n^{4/7}(\log n)^{-2}$" coincide.
- The normalization (2.2)-(2.3) is the same, $\Lambda$ is restricted to $\{1,\dots,N-1\}$ in both, and the excluded sets $\emptyset$ and
  $\{0\}$ are the same.

**Same use as in Bourgain's Theorem 1, and no more.**
- Bourgain uses Prop. 2 in (3.15), for $\tilde\Lambda=D\Lambda$, at levels up to $K\sqrt n$ (plus one).
- The write-ups use it at level $n_0(n)$, for $UE$ and $DE$.
- Bourgain additionally uses (3.4) per pair, which Proposition C replaces by a proved averaged bound.
- So Theorem A uses Prop. 2 no more than Bourgain's own proof does, and uses no other unproved input.

**What is disclosed.**
- The journal version's Prop. 2 could not be compared with arXiv v1 (CONSTRUCTOR line 50). This auditor had the same restriction.
- $C$ is not explicit because the threshold $n_A$ in Prop. 2 is unspecified (lines 499-500).
- The lower half is attributed to [B14, journal Theorem 1] (lines 502-506).

**Plausibility of Prop. 2 (not a proof; no inconsistency found).**
- *Single coefficients.* These are prime-count discrepancies. For example, $\hat\Lambda(\{n-1\})\approx2^{-n}(2\psi(N/2)-\psi(N))$, which
  is $\ll e^{-c\sqrt n}$ by the PNT. Since $e^{-2c\sqrt n}\ll e^{-n^{3/7}}$, there is no conflict.
- *Random model.* The predicted mass is $\approx n2^{-n}e^{O(n^{4/7})}$.
- *Numerics.* No numerical test is possible, because $n_0(n)=0$ for $n<743$.

**Caveat on the target statement.** The sentence "we leave this as an interesting open problem" does not occur in arXiv v1 (checked by
text search). It is quoted from journal p. 298 in `STATUS.md` 1b and was not re-verified here.

### (8) The reflection route (ALT)

**Lemmas 4.1-4.3: re-derived, correct.**
- *Lemma 4.1.* $2^n-y=(2^n-1-y)+1$, with no carry, because digit $0$ of $2^n-1-y$ is $0$.
- *Lemma 4.2, part 1 (signs).* $\hat{g'}(S)=(-1)^{|S\setminus0|}\hat g(S)$.
- *Lemma 4.2, parts 2-3 (pair functionals).*
  - $R_{g'}(h)=R_g(-h)=R_g(h)$.
  - For $P_D$ and $Q$: the terms with $0\in\{j,k\}$ vanish by parity, and the constraint $z_j=1,z_k=0$ becomes $x_j=0,x_k=1$.
- *Lemma 4.3.* $h$ is monotone, $\mathbb Eh=\frac12-\mu$, $I'(h)=I'(f)$, and $\langle g',h\rangle=a-\langle g,f\rangle$.
- All of these pass exact check X8.

**Theorem 1 (Steps 1-5): re-derived, correct.**
- The constants check: $\frac12+\sqrt{17/4}\le3$, and $\frac94$ in Step 3 (using $2m+1\le2n$).
- Exact check X9 confirms the table, the main-term decomposition and Lemma 2.5.

**Theorems 2 and 3: correct.**
- Theorem 2 and Theorem 3(a), the black-box reflection, are correct.
- Theorem 3(b) is (S2) in disguise. With $y=\varphi(x)$, we have $|y|-1=n-|x|$, $g'(y)=g(x)$ and $1-h(y)=f(x)$.
- The constants in 3(b) are right: $\frac{(n-1)a\mu}{(n-1)/2-t}\le2a\mu+\frac{8a\mu t}{n-1}$, and $2|\sigma_1|+12n\delta/\sqrt2\le11n\delta$.
- Theorem 3(c) needs $n\ge70$, which is equivalent to $16\log n\le n-1$; at $n=70$, $16\log70=67.98\le69$.

**Agreement with the other write-ups.** CONSTRUCTOR Remark 10.3 and ALT Remark 4.4 agree. KILLER's check (b) confirms
$D(\Lambda')(2^n-y)=U\Lambda(y)-\Lambda(y-1)$ exactly on odd $y$ (`rerun_killer_pairs.txt`).

**Extensions: correct (conditional on Prop. 2 where stated).**
- *Theorem U.* $M=f\circ\oplus1_A$ is monotone, $Q$ is invariant under translation by $1_A$, and $P_D\le Q$.
- *Lemma 7.2.* The decomposition uses $\alpha(y)$, which is monotone and satisfies $\alpha\equiv F-F(0)\pmod2$.
- *Theorem K.* Follows by linearity.
- *Lemma 7.3.* Part (i) gives $2(2^t-1)+1$. Part (ii) uses $d(\neg G)\le d(G)+1$ and subadditivity of drops for $\wedge$ and $\vee$.
- *Corollary C.* Correct.
- *Optimality.* Take $f=1_{\rm odd}1_{\rm composite}$, computable with $\lceil\log_2(n+1)\rceil$ NOT gates. Then $\sum\Lambda f=O(n2^{n/2})$
  while $2\#\{f=1\}\sim2^n$.

**ALT's Theorem A is weaker than CONSTRUCTOR's, but correct as stated.** It has an extra $2^n/n$ coming from $L/n^2$ with
$t=\sqrt{(n-1)\log n}$, and its term $11n\delta$ is not multiplied by $\sqrt\mu$.

---------------------------------------------------------------------------------------------------------------------

## 2. Issue list (line-referenced)

**Fatal:** none. **Serious:** none.

**Minor issues in CONSTRUCTOR.md:**

| # | Lines | Issue | Fix |
|---|---|---|---|
| C-1 | 23-24 | In "the right side is at most $\sqrt2C2^n\mu^{1/4}n^{-1/28}\log n\le C2^nn^{-1/28}\log n$", the second inequality needs $\sqrt2\mu^{1/4}\le1$, i.e. $\mu\le\frac14$. For $\mu\in(\frac14,\frac12]$ it fails by up to a factor $2^{1/4}$. The conclusion is still true, directly from $\sqrt I\le n^{1/4}$ (D2). | Write $\le C2^n\min(1,\sqrt2\mu^{1/4})n^{-1/28}\log n$, or derive the last bound from $I\le\sqrt n$. |
| C-2 | 51-52 vs 496-497, 624 | Two different versions of "what is needed from Prop. 2" appear: $\eta(n_0(n))\le n^{-4/7}$ (line 52) and $\eta(n_0(n))\le\frac18n^{-4/7}(\log n)^2$ (lines 496 and 624). Both suffice. | Use one formulation throughout. |
| C-3 | 496-497, 624 | "this is all that item 2 needs" and "sufficient for Theorem A with the same error term" are slightly inaccurate. Item 2 needs $\beta^2+\eta\le\frac18n^{-4/7}(\log n)^2$, which also uses the unconditional smallness of $\beta$. At the stated threshold item 2 is $(1+o(1))\Theta$, so the constant grows. | Add "with $C$ replaced by $C+1$", or require $\eta\le\frac1{16}n^{-4/7}(\log n)^2$. |
| C-4 | 166-176, 699-700 | The sieve theorem is quoted second-hand, from arXiv:2602.07558, and line 176 calls the [BS07] restatement of [IK04, Thm 6.7] "garbled". This auditor read [BS07, Lemma 2.2] legibly (§3). It gives the needed shape directly: constant $16C_{\rm tw}$ instead of $8C_{\rm tw}$, error $O((\log\log Y+\log\log|h|)/\log Y)$, uniform for $|h|\le2^{n+1}$. The [HR74] statement is also confirmed by a refereed open-access source, [RSS96, Lemma 2.5], which attributes it to Bombieri-Davenport and Kondakova-Klimov. | Cite [RSS96, Lemma 2.5] and [IK04, Thm 6.7] via [BS07, Lemma 2.2]. Name Bombieri-Davenport (1966) as the primary source. Delete "garbled". |
| C-5 | 202 | "$p_{k+1}\le(k+1)^2$" is false for $k=0$ ($p_1=2$). This is harmless, because the next line uses $(k+1)^2+3$, which bounds $p_{k+1}$ for all $k\ge0$. | State $p_{k+1}\le(k+1)^2+3$. |
| C-6 | 187; 245-248; 605 | The absolute constant is named $K_R$ while $R$ is the running variable in the same display, so it reads as if it depends on $R$. | Rename it, e.g. $K_{\rm Rom}$. |
| C-7 | 542-543 | "the ratio tends to $1$ for $\mu\ge n^{-1/21}(\log n)^2$" is correct but not sharp; $\mu\gg n^{-1/21}(\log n)^{4/3}$ suffices. | Optional. |

**Minor issues in ALT.md:**

| # | Lines | Issue | Fix |
|---|---|---|---|
| A-1 | 346-347 | Corollary A3 says "this is $\sim\frac{2^{n+1}\mu}{n\log2}$ under the hypothesis of A2". The displayed error $O(\frac{2^n}nn^{-1/28}\log n)$ is not $o(\frac{2^{n+1}\mu}{n\log2})$ when $\mu\approx n^{-1/14}(\log n)^3$. The "$\sim$" needs A2's refined error (the $\sqrt{I'}$ term of Theorem A combined with the level-1 inequality). | Say "using the error term of Corollary A2". |

**Withdrawn during the audit** (suspected, then checked and found correct):
- CONSTRUCTOR 116-117: the thresholds "$n\gtrsim750$" and "$n\gtrsim2\cdot10^4$" are right. $X(n)=1$ at $n\approx743$ and $X(n)=3$ at
  $n\approx2.14\cdot10^4$.
- ALT 341: O'Donnell's sharp constant $2$ in the level-1 inequality is verified (§3).
- CONSTRUCTOR 258-267: the Bshouty-Tamon quotes are verified (§3).

**Slips in [B14] (arXiv v1) confirmed by this audit** (these are not issues in the write-ups):
- (3.4) is stated per pair.
- The typo in (3.8).
- $\frac{n-1}2$ in (3.9) should be $\frac{n+1}2$.
- "$\frac12\hat{\tilde\Lambda}(\phi)$" should be "$\frac12\hat\Lambda(\phi)$".
- (3.15) can exceed the range of (2.4) by one level.
- The cross-reference slips listed in CONSTRUCTOR 10.5.

---------------------------------------------------------------------------------------------------------------------

## 3. Sources verified (read-only web and local copies)

**[B14], arXiv:1211.6760v1 (local TeX).**
- Prop. 2, (2.4), verbatim: "Let $n_0< n^{4/7} (\log n)^{-2}$. Then for $n$ large enough $\sum_{|S|\leq n_0, S\not= \phi, \{0\}} |\hat\Lambda(S)|^2 < e^{-n^{3/7}}$."
- (3.4): "Using a simple upper bound sieve (cf. \cite{I-K}, Th. 6.7), one has for $j\not= k$ ...".
- (3.15)-(3.16): "$\sum_{2<|S|\leq K\sqrt n} |\hat{\tilde \Lambda} (S)|^2 < n^2 e^{-n^{3/7}}$ assuming $K<n^{\frac 1{14}} (\log n)^{-2}$."
- Journal version (doi:10.1007/s11854-014-0033-6): only the abstract and the reference list were visible; pp. 299-307 were not accessible.

**[HR74, Thm 3.11] (H. Halberstam, H.-E. Richert, *Sieve Methods*, 1974, p. 117).** The book was not seen. Three secondary sources agree:
- **arXiv:2602.07558, Lemma 2.** Its wording matches the quotation in CONSTRUCTOR 166-170 verbatim, including "where the implied constant
  factor used in the $O$-term is absolute and does not depend on $h$". It also points to Riesel-Vaughan, Ark. Mat. 21 (1983) 45-74,
  Lemma 5, for explicit bounds valid for all $x>1$ (not read).
- **arXiv:2605.15758.** It states the same theorem for $x\ge2$, uniformly in the shift.
- **[RSS96] K. Ramachandra, A. Sankaranarayanan, K. Srinivas, "Problems and results on $\alpha p-\beta q$", Acta Arith. 75 (1996)
  119-131, doi:10.4064/aa-75-2-119-131, Lemma 2.5** (open access; mathematics transcribed):
  "Let $h$ be any non-zero integer. Then the number of primes $p\le x$ for which $p+h\,(=p')$ is again prime is
  $\le8\prod_{p>2}(1-\frac1{(p-1)^2})\prod_{2<p\mid h}\frac{p-1}{p-2}(1+O(\frac{\log\log x}{\log x}))\frac x{(\log x)^2}$, uniformly in
  $h$ provided $h$ is even. If $h$ is odd the number in question is $\le1$."
  Its remark reads: "For the proof of this lemma we refer to Theorem 3.11 on page 117 of [2]. This result is due to E. Bombieri and H.
  Davenport ... and independently also to L. F. Kondakova and N. I. Klimov ... Both these discoveries use the Selberg sieve."
- **Primary source** (not read): E. Bombieri, H. Davenport, "Small differences between prime numbers", Proc. Roy. Soc. London Ser. A 293
  (1966) 1-18.

**[IK04, Thm 6.7], via [BS07] W. D. Banks, I. E. Shparlinski, J. Aust. Math. Soc. 82 (2007) 133-147, Lemma 2.2** (mathematics transcribed):
- Hypotheses: $a_j,b_j$ are integers with $E=\prod_ja_j\prod_{i<k}(a_ib_k-a_kb_i)\ne0$, and $\nu(r)<r$ for every prime $r$, where $\nu(r)$
  is the number of roots of $\prod_j(a_jn+b_j)$ modulo $r$.
- Conclusion: for $X\ge Y>1$,
  $\#\{X-Y<n\le X:\ a_jn+b_j\text{ prime},\ j\le g\}\le2^gg!\prod_r(1-\frac{\nu(r)}r)(1-\frac1r)^{-g}\frac Y{\log^gY}\big(1+O(\frac{\log_2Y+\log_2|E|}{\log Y})\big)$,
  "where the implied constant depends only on $g$".
- Here $\log_2$ is the iterated logarithm; with $\log^2$ in its place the bound would be void.
- For $g=2$, $(a,b)=((1,1),(0,h))$ this gives $E=h$, and the product equals $\mathfrak S(h)$.

**[BT96] N. H. Bshouty, C. Tamon, J. ACM 43 (1996) 747-770 (author copy).** Lemma 4.1, Theorem 4.3 ("Main Theorem", including the
constant $1.062$), Theorem 4.4, Lemma 4.5 and Remark 5.1.2 match CONSTRUCTOR 258-267.

**R. O'Donnell, *Analysis of Boolean Functions* (2021 arXiv edition).** Remark 5.28: "The bound in the Level-1 Inequality has a sharp
form, $W^1[f]\le2\alpha^2\ln(1/\alpha)$". It is proved in Exercise 9.18, for $f:\{-1,1\}^n\to\{0,1\}$ with mean $\alpha\le\frac12$. This
confirms ALT line 341.

**Not re-verified** (standard, and only their usual textbook forms are needed):
- [MV07, Thm 6.9]: the PNT with de la Vallée Poussin error.
- [Hoe63, Thm 2].
- Hardy-Wright, Thm 328.
- Tenenbaum's exercise (a cross-check only, not load-bearing).

---------------------------------------------------------------------------------------------------------------------

## 4. Scripts run (all from `targets/monotone-pnt/code/`, with outputs in `code/auditor1/`)

| Script | Arguments | Result |
|---|---|---|
| `constructor/check_constructor.py` | `14 18 22` | "SUMMARY: ALL CHECKS PASSED" (75 s); `rerun_constructor.txt` |
| `alt/alt_checks.py` | `all 22` | "Part E ALL PASSED: True" (E1-E11; E5-E6 skipped for $n\ge9$ by design). Parts L, L3 and R are consistent with ALT §10. `rerun_alt.txt` |
| `killer/check_identities.py` | none | Walsh identities exact (max error 0); digit flips 0 mismatches; comparison slacks $\ge0$. `rerun_killer_identities.txt` |
| `killer/check_table.py` | `20 22` | The table of $\widehat{U\Lambda}$ and $\widehat{D\Lambda}$ at levels $\le2$ matches the prediction (deviations of the size of $\eta$); the $\beta$ identity holds. `rerun_killer_table.txt` |
| `killer/pairs_and_reflection.py` | `22` | Per-pair sums equal $2C_{\rm tw}g(h)$ to 0.3%; odd shifts give 0; the reflection identity is exact. `rerun_killer_pairs.txt` |
| `killer/test_functions.py` | `20` | 24 test functions; deviations consistent with Theorem A$'$. `rerun_killer_testfun.txt` |
| `killer/one_layer.py` | `16 20` | max one-layer error $\times\sqrt n\approx0.67$-$0.68$. `rerun_killer_onelayer.txt` |
| `auditor1/audit1_checks.py` | `exact 6 8 10` | EXACT: 51 OK, 0 FAILED (X1-X9). `out_exact.txt` |
| `auditor1/audit1_checks.py` | `lambda 16 18 20` | NUMERICAL: ALL OK, covering (7.1), the Hoeffding splits, the two-sided Theorem A$'$ inequality, $\beta$ and Lemma L1. `out_lambda.txt` |
| `auditor1/audit1_checks.py` | `sieve` | $g(2^r-1)$ exact for $r\le72$; the Lemma C2(c) product; pair counts against the sieve bound; odd shifts. All OK. `out_sieve.txt` |

The scripts in `numerics/` were not rerun, because they write into `numerics/results`.

---------------------------------------------------------------------------------------------------------------------

## 5. Notes for the blind reconstruction

1. **Proposition C** is the only arithmetic input besides the PNT. Only this shape is needed: "absolute constant $\times\,g(h)\,x/\log^2x$,
   uniformly in even $1\le h\le x$", together with Romanoff-type averaging over $h=2^j(2^r-1)$. Either [HR74, Thm 3.11] or [IK04, Thm 6.7]
   provides it.
2. **Level bookkeeping.**
   - $\widehat{UE}(S)$ for $|S|\le m$ involves $\hat E$ at levels $\le m+1$.
   - Prop. 2 must be applied at level $m+1=n_0(n)$, not at $m$.
   - $\hat E(\{0\})=\beta\ne0$ must be kept.
3. **(S2) is the whole novelty of the upper bound.** It is elementary, but its direction ($Df\ge(n-|x|)f$ for monotone $f$) and the
   nonnegativity of the dropped terms should be re-derived independently.
4. **Remaining risks.**
   - (a) Prop. 2 itself. It is the only gap, and it is unproved.
   - (b) The sieve theorem is cited rather than proved. It is a standard result, and three independent statements of it agree.
   - (c) The PNT error term and Hoeffding's inequality, both standard.
   - Nothing else in Theorem A$'$ or in the implication "Prop. 2 $\Rightarrow$ Theorem A" depends on unverified material.
