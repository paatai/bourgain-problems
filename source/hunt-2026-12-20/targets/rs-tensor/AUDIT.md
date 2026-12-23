# AUDIT — P372 (rs-tensor): Rademacher-Sidon versus two- and three-fold tensor Sidon

Hostile audit, 22 December 2026, 04:48 to 05:45 UTC. AI-generated, like the claim itself.
Audited text: `CONSTRUCTOR.md` as of 22 December 2026, 04:33 UTC (660 lines, md5 `ca278bd20d48d50780052b25654f035c`).
Scripts and outputs of this audit are in `audit/`. Downloaded papers are kept outside the repository.

| Part | Verdict |
|---|---|
| Theorem 1 and Corollary 2 (RS implies $\otimes^3$-Sidon) | **VALID WITH MINOR FIXES** (F1, F3, F4 in §6) |
| Theorem 5 (RS does not imply $\otimes^2$-Sidon) | **VALID** (F2 in §6 corrects sentences about it, not the theorem or its proof) |

I found no mathematical error. Both proofs can stay as written. The fixes are one added remark, because
Bourgain–Lewko take the supremum over all points and not the essential supremum, and corrections to what the text says
about Pisier's open questions. With the added remark, P372 is answered completely: yes for the three-fold tensor, no
for the two-fold tensor.

Abbreviations. RS = Rademacher-Sidon.
**BL** = Bourgain, Lewko, Ann. Inst. Fourier 67 (2017) 1321–1352 (read in the published PDF; arXiv:1504.05290).
**MRL** = Pisier, Math. Res. Lett. 24 (2017) 893–932 (read in the published PDF and in arXiv:1602.02430v6).
**JFAA** = Pisier, J. Fourier Anal. Appl. 25 (2019), read as arXiv:1704.02969v5.
**Survey** = Pisier, arXiv:1607.01053v3.

---

## 1. Claim as stated

* **Theorem 1.** Let $\psi_1,\dots,\psi_N$ and $\varphi_1,\dots,\varphi_N$ be in $L_\infty(T,m)$, $m$ a probability,
  with $\|\varphi_n\|_\infty\le1$, $\int\varphi_n\psi_k\,dm=\delta_{nk}$, $\|\psi_n\|_\infty\le C'$, and
  $\sum|a_n|\le\alpha\,\mathbb E\|\sum\varepsilon_na_n\psi_n\|_\infty$ for all $a$. Then
  $\sum|a_k|\le8\alpha^4C'^3\,\|\sum a_k\,\psi_k\otimes\psi_k\otimes\psi_k\|_\infty$ for all $a\in\mathbb C^N$.
* **Corollary 2.** For an orthonormal system with $\|\psi_n\|_\infty\le M$: RS $\Leftrightarrow$ $\otimes^3$-Sidon
  $\Leftrightarrow$ $\otimes^k$-Sidon for every $k\ge3$ $\Leftrightarrow$ $\otimes^k$-Sidon for some $k\ge3$. RS with
  constant $\alpha$ gives $\otimes^3$-Sidon with constant $8\alpha^4M^5$.
* **Theorem 5.** For $N=2^L-1$ there is a real orthonormal system of $2N$ functions on a finite probability space, with
  $|\psi_i|\le\sqrt2$, that is RS with constant $4\sqrt2$ (real coefficients) or $8\sqrt2$ (complex coefficients) and
  whose $\otimes^2$-Sidon constant is at least $\sqrt{N/(2\log(4N+4))}$. One infinite real orthonormal system bounded by
  $\sqrt2$ is RS and not $\otimes^2$-Sidon.
* **Corollary 6** combines the two: Sidon $\Rightarrow\otimes^2\Rightarrow\otimes^3\Leftrightarrow\otimes^k$ ($k\ge3$)
  $\Leftrightarrow$ RS, and the first two arrows cannot be reversed.

## 2. Does it answer the sheet's question

The sheet quotes BL, "Note added": *"This raises the problem of deciding if Rademacher-Sidonicty implies that the three
or two-fold tensor is Sidon."*

| | Bourgain–Lewko | Claim | Match |
|---|---|---|---|
| Space | "Let (Ω, μ) denote a probability space" | any probability space (Thm 1); a finite space, or a countable product of finite spaces (Thm 5) | yes |
| Systems | uniformly bounded orthonormal systems of complex-valued functions | the same (Cor. 2); real, orthonormal, bounded by √2 (Thm 5) | yes |
| Coefficients | "for all complex numbers {a_j}" | complex, in both theorems | yes |
| Supremum | over all points $x\in\Omega$, in (1.1) and (1.2) | essential supremum | Thm 5: yes. Thm 1: after F1 |
| Constant | some $\gamma>0$ for the whole system | the same, $\gamma=1/\alpha$ | yes |
| Three-fold tensor | open | yes, Corollary 2 | answered |
| Two-fold tensor | open | no, Theorem 5 | answered |

Comments.

1. **Supremum.** BL (1.1) and (1.2) use $\sup_{x\in\Omega}$; in their §7 they write $\|\cdot\|_{L^\infty(\Omega)}$ for the
   same quantity. `CONSTRUCTOR.md` §1 reads the supremum as an essential supremum. For Theorem 5 this makes no
   difference, because every point of $T_L$ has positive mass and finite sums over the infinite system depend on finitely
   many coordinates. For Theorem 1 the two versions are not formally equivalent: with pointwise suprema both the
   hypothesis and the conclusion are weaker. The pointwise version follows from Theorem 1′ in a few lines (F1).
2. **Standing hypotheses for Theorem 5.** The system is orthonormal, uniformly bounded, real, and lives on a probability
   space, so it satisfies every hypothesis of BL and of MRL Theorem 2.7 (take $\varphi_n=\psi_n$ as the bounded
   biorthogonal system). The infinite system lives on a countable product of finite uniform spaces, which is isomorphic
   mod 0 to $[0,1]$.
3. **Conjugates.** If one prefers $\psi_k\otimes\bar\psi_k$ or $\psi_k\otimes\bar\psi_k\otimes\psi_k$, Theorem 1′ covers
   every choice for $k=3$ ($\bar\psi$ is RS with the same constant), and Theorem 5 is real.
4. **P368.** Its first part ($\psi_2(C)$ systems, two-fold tensor) is Pisier's MRL Theorem 1.1. Its "Note added" part is
   exactly P372 and is settled with it.
5. **No conflict with P369.** BL add that the statement "would follow from an affirmative answer to Problem 10.3". The
   sheet P369 records a negative answer to Problem 10.3 (AI-generated, unrefereed), so Theorem 5 contradicts nothing there.

**Conclusion.** The theorems answer the question on the sheet, in both cases and for the class of systems of the source.

## 3. Step-by-step check

### A. Theorem 1 (`CONSTRUCTOR.md` §3)

1. **Reductions (start of §3). OK.** $1=\langle\varphi_k,\psi_k\rangle\le C'$. Changing $\varphi_n$ on a null set to get
   $|\varphi_n(s)|\le1$ for every $s$ is harmless and is needed later, since Lemma 3 is applied for each $s$.
2. **Lemma 1. OK.** $(\varepsilon,\zeta)\mapsto\varepsilon\zeta$ is a bijection $\{\pm1\}\times\{1,i\}\to\mu_4$, so
   uniform measure goes to uniform measure. RS is applied to $(\zeta_na_n)$, which needs RS for complex coefficients.
   This is what hypothesis 4 says.
3. **Lemma 2(a), interior point. OK.** $h_z=\lambda\bar z_n\varphi_n$ gives exactly $\lambda e_n$: the biorthogonality
   kills the coordinates $k\ne n$ and $\mathbb E[z_k\bar z_n]=\delta_{kn}$. Convexity gives the whole $\ell_1$-ball,
   because $|\lambda|\le1$ is allowed.
4. **Lemma 2(b), closure. OK.** Real-linear functionals on $\mathbb C^N$ are $x\mapsto\mathrm{Re}\sum c_nx_n$; separation
   from a *closed* convex set gives the strict inequality used. The supremum over $\mathcal H$ splits over $z$ because the
   $h_z$ are independent choices, and equals $\mathbb E_z\|F_z\|_\infty$ with $F_z=\sum c_nz_n\psi_n$. Lemma 1 gives the
   contradiction.
5. **Lemma 2(c), leaving the closure. OK.** $\sum|q_n|\le1$, so $\lambda p=\lambda p'+(1-\lambda)q\in\mathcal C$, and
   scaling by $(1+\eta)\alpha$ gives diagonal exactly 1 and $\|h_z\|_1\le\kappa=(1+\eta)\alpha$. No closedness of
   $\mathcal C$ is needed. No measurability in $z$ is needed, since $G$ is finite.
6. **Lemma 3, positivity and mean. OK.** $|c_n|\le1$, $\epsilon\le1$ give $\nu\ge0$. For $\alpha\ne\emptyset$ the mean of
   $\chi_{\beta,\gamma}(z)\chi_{\beta,\gamma}(z')$ is $(\mathbb E\chi_{\beta,\gamma})^2=0$, so $\mathbb E\nu=1$.
7. **Lemma 3, distinct characters. OK.** $(\beta,\gamma)$ corresponds to the exponent vector with entries 1 on $\beta$, 3
   on $\gamma$, 0 elsewhere. In $\mathbb Z/4$ the values 0, 1, 3 are different, so distinct pairs give orthogonal
   characters. (For signs they would collide, since $\bar z=z$. Using signs and splitting $c$ into its real and imaginary
   part would also work and would make Lemma 1 unnecessary; this is an option, not a correction.)
8. **Lemma 3, coefficients and bilinear bound. OK.** $|\lambda_{\beta,\gamma}|\le\epsilon^{|\alpha|-1}2^{-|\alpha|}\le\epsilon/4$
   for $|\alpha|\ge2$. The expansion is diagonal in the product characters, so Bessel for $A$ and $B$ and Cauchy–Schwarz
   give $\frac\epsilon4\|A\|_2\|B\|_2$.
9. **Lemma 3, removal of the conjugate-linear part. OK.** $\sum_\omega\bar\omega\,\omega=4$ and
   $\sum_\omega\bar\omega^2=0$ on $\mu_4$, so $\tau_c+\rho_c=D_c$ exactly. The factor $\frac12\cdot4=2$ gives $4/\epsilon$
   and $\epsilon/2$. The rotation acts on $z$ only and preserves the uniform measure.
10. **§3.4, choice of $\epsilon$. OK.** $\kappa C'\ge|\beta_{kk}|=1$ and $C'\ge1$ give $\epsilon=(\kappa^2C'^3)^{-1}\le1$.
11. **§3.4, measurability and size of $\mu$. OK.** By (L4) the dependence on $s$ is polynomial in the bounded functions
    $\varphi_n,\bar\varphi_n$, so $\mu$ is a finite sum of products and Tonelli applies. $\|\mu\|_1\le4\kappa^2/\epsilon$.
12. **§3.4, pairing. OK.** Only finite sums are exchanged with integrals. The $D$-part is
    $\sum_n\theta_n\varphi_n(s)\beta_{nk}^2$, with $\beta_{nk}^2$ and not $|\beta_{nk}|^2$; that is harmless, because
    integration against $\psi_k(s)$ leaves only $n=k$. This is the only place where the third factor is used, and it
    needs the full biorthogonality $\langle\varphi_n,\psi_k\rangle=\delta_{nk}$, which is a hypothesis.
13. **§3.4, error term. OK.** $|e_k|\le\int|\psi_k|\cdot\frac\epsilon2\|H_k\|_2^2\,dm\le C'\frac\epsilon2\kappa^2C'^2=\frac12$.
14. **§3.4, constant. OK.** $\frac12\sum|a_k|\le4\kappa^4C'^3\|\Psi\|_\infty$; $\eta\to0$ gives $8\alpha^4C'^3$.
15. **Theorem 1′. OK.** The interior point is replaced by $g_n=\overline{\mathrm{sgn}\,\psi_n}\mathbf 1_{A_n}/\int_{A_n}|\psi_n|$,
    which makes $\mathcal C$ contain an $\ell_1$-ball of positive radius (depending on $N$ and the system, but the radius
    does not enter $\kappa$). The rest is the same with $\beta^{(1)}_{nk}\beta^{(2)}_{nk}$.

**A second derivation.** The case $k=3$ also follows from published statements of Pisier. Let $(g_n)$ be i.i.d. complex
Gaussian variables on $(\Omega_0,\mathbb P)$. RS, applied to the coefficients $g_na_n$, gives
$\sum|a_n|\le c\,\alpha\,\mathbb E\|\sum g_na_n\psi_n\|_\infty$, and Hahn–Banach, as in the proof of MRL Prop. 2.3, gives an
operator $u:L_1(\mathbb P)\to L_1(m)$ of norm at most $2c\alpha$ with $\int u(g_n)\psi_n\,dm=1$ for all $n$. Take
$\psi^1_n=\psi_n\otimes\psi_n$ and $\varphi^1_n=\varphi_n\otimes u(g_n)$. These are biorthogonal, and $(\varphi^1_n)$ is
dominated by $(g_n)$ because $|\varphi_n(s)|\le1$ (contraction principle, MRL (1.5); this is the idea of MRL Remark 2.5).
Take $\psi^2_n=\psi_n$ and $\varphi^2_n=u(g_n)$. MRL Remark 1.13 says that for Corollary 1.12 "it suffices to have
$(\psi^1_n)$ biorthogonal to $(\varphi^1_n)$ and to have $\int\varphi^2_n\psi^2_n=1$ for all $n$." The conclusion of
Corollary 1.12 is then that $(\psi_n\otimes\psi_n\otimes\psi_n)$ is Sidon. I read the proof of Corollary 1.12: it uses
only that the products are biorthogonal, so the remark is right. The answer for $k=3$ therefore does not depend on the
details of §3 of the claim.

### B. Corollary 2 (`CONSTRUCTOR.md` §4)

1. **Normalisation. OK.** $\tilde\varphi_n=\bar\psi_n/M$, $\tilde\psi_n=M\psi_n$: bounds 1 and $M^2$, RS constant
   $\alpha/M$, and $8(\alpha/M)^4M^6\cdot M^3=8\alpha^4M^5$. In the biorthogonal case $8\alpha^4C'^3C''^2$ is right.
2. **(ii) ⇒ (iii). OK.** MRL Remark 1.17: "for a uniformly bounded orthonormal system, $\otimes^k$-Sidon implies
   $\otimes^{k+1}$-Sidon", with the integration argument reproduced in the text. $\|\psi_n\|_1\ge1/M$ is right.
3. **(iv) ⇒ (i). OK, by citation.** BL Theorem 1.4 (Theorem 4 in the arXiv version): "If the k-fold tensor of an OS is
   Rademacher–Sidon then the system itself is Rademacher–Sidon", proved as Prop. 7.1 for a complex OS bounded by $M$.
   MRL Remark 2.6 proves it for uniformly bounded systems without orthogonality, through Chevet's inequality, with
   Gaussian coefficients; MRL §2 notes that Gaussian and sign versions are equivalent for bounded systems. In BL's proof
   the constant $M^{k-1}$ is dropped in the statement of Lemma 7.2 and appears in its proof; this is harmless. The
   implication is not needed for P372.
4. **From finite to infinite systems. OK.** Every property is a uniform statement about finite subfamilies.

### C. Theorem 5 (`CONSTRUCTOR.md` §4A)

1. **Step 1, $p\ge\frac12$. OK.** Hoeffding for $N$ independent signs: $2e^{-t^2/(2N)}=2/(4N+4)$; union over $N+1$ points
   gives $\frac12$. So $U$ is not empty.
2. **Step 2, invariance. OK.** $S_{x\cdot w(z)}(y)=S_x(y+z)$ because $w_n(z)w_n(y)=w_n(y+z)$.
3. **Step 3, orthonormality. OK.** For $n\ne k$ the translation by $z$ with $w_{n+k}(z)=-1$ is a bijection of $U$ that
   changes the sign of $x_nx_k$. $x\mapsto-x$ gives mean zero. The change $(u_n,v_n)\to(f_n,g_n)$ is orthogonal.
   $|\psi_i|\in\{0,\sqrt2\}$.
4. **Step 4, reduction to $x$. OK.** $T$ is the full product $U\times Y$, so $\max_T(A+B)=\max_UA+\max_YB$; $\max_YB\ge0$
   because $B$ has mean zero.
5. **Step 4, conditioning. OK.** $\alpha_n=\varepsilon_n(a_n+\delta_nb_n)$ with $\delta=\varepsilon\varepsilon'$, and
   $\varepsilon$ is uniform and independent of $\delta$. $x^*_n=\varepsilon_n\sigma_n(\delta)$ also in the case
   $\alpha_n=0$ (there $\sigma_n=1$), so $x^*$ is uniform given $\delta$, while $\sum|\alpha_n|$ depends on $\delta$
   only. The expectation therefore factors with $P(x^*\in U\mid\delta)=p$. I looked for a hidden correlation here and
   there is none.
6. **Step 4, constant. OK.** $\frac12(|a+b|+|a-b|)=\max(|a|,|b|)\ge\frac12(|a|+|b|)$, so the constant is
   $2\sqrt2/p\le4\sqrt2$.
7. **Step 4, complex coefficients. OK.** Real functions, so the norm dominates that of the real and of the imaginary part;
   this costs a factor 2.
8. **Step 5, tensor identity. OK.** $f\otimes f-g\otimes g=u\otimes v+v\otimes u$, so
   $\Phi=\frac1{2N}(S_x(y')+S_{x'}(y))$. Both terms are at most $t$ because $x,x'\in U$, for **all** pairs of points. The
   coefficients have $\ell_1$-norm 1. So $K\ge N/t$.
9. **Step 6, one infinite system. OK.** Mean zero and independent coordinates give orthogonality between blocks. For
   real mean-zero $F_L$ on independent coordinates, $\max\sum F_L=\sum\max F_L$ and $\min\sum F_L=\sum\min F_L$, so
   $\|\sum F_L\|_\infty\ge\frac12\sum\|F_L\|_\infty$. This is applied for each fixed choice of signs and then averaged.
   Constants $8\sqrt2$ and $16\sqrt2$ are right. Coefficients supported on one block give the lower bound for the tensor.
10. **Optimality remark after the statement. OK.** $\sum|a_i|\le\sqrt n\,\|a\|_2$ and orthonormality of $\psi_i\otimes\psi_i$.

### D. The other statements

1. **Corollary 3. OK**, except for the parenthesis on Pisier's Remark 2.8 (F2).
2. **Corollary 6. OK**, except for its last sentence (F2). "$\otimes^2$-Sidon does not imply Sidon" uses JFAA Theorem 1 and
   MRL Theorem 1.1; the two definitions of subgaussian agree as stated. This part is not needed for P372.
3. **"Consistency with Theorem 1" at the end of §4A. OK.** The value at the diagonal point is $\sqrt2$.
4. **§6, sufficient condition for $k=2$. OK.** With $\epsilon=(2\kappa^2C'^2)^{-1}$ the error is at most $\frac14$, the leak
   at most $\frac14$, and the constant is $16\kappa^4C'^2$.
5. **§6, "not subgaussian uniformly in $L$". OK.**
6. **Proposition 4. OK.** (a), (b), (c) checked by hand; in (d) the $\varepsilon$-net estimate on $N^3$ points and the factor
   $\sqrt2$ between complex and real Gaussians (MRL (1.4)) are right.

### E. Do Theorems 1 and 5 contradict each other?

No. If one of them were wrong, the systems of Theorem 5 would be the first place to see it, so I checked them directly.

* **A direct proof of $\otimes^3$ for these systems, without Theorem 1.** Let $a,b\in\mathbb R^N$,
  $F=\sum a_nf_n^{\otimes3}+b_ng_n^{\otimes3}$ and $\theta\in\{-1,1\}^N$.
  (1) If $x',\theta x'\in U$, evaluate $F$ at $(x,0),(x',y'),(\theta x',y'')$ and average over $x\in U$, $y',y''\in Y$.
  Everything cancels except $2^{-3/2}\sum\theta_n(a_n-b_n)$.
  (2) If $x,x',\theta xx'\in U$, evaluate $F$ at $(x,y),(x',y'),(\theta xx',y'')$ and average over $y,y',y''\in Y$. What
  is left is $2^{-3/2}\sum\theta_n(a_n+b_n)$.
  Such points exist for every $\theta$ if $|U|2^{-N}>\frac23$. With the threshold $t=\sqrt{2N\log(8N+8)}$ in the
  definition of $U$ one has $|U|2^{-N}\ge\frac34$ for every $L$. Then $\|F\|_\infty\ge2^{-5/2}(|a|_1+|b|_1)$, so the
  $\otimes^3$-Sidon constant for real coefficients is at most $4\sqrt2$, while the $\otimes^2$ constant tends to infinity.
* **The construction of Theorem 1, carried out on these systems.** Step 4 suggests an explicit family for Lemma 2. Given signs
  $(\varepsilon,\varepsilon')$, let $x_n=\varepsilon_n$ if $\varepsilon_n=\varepsilon'_n$ and an independent fair sign
  otherwise; let $h$ be $2\sqrt2/p$ times the law of $x$ restricted to $U$, with $y$ uniform. It satisfies Lemma 2 (for sign
  multipliers, $\kappa=2\sqrt2/p\le4\sqrt2$) and has
  $\beta_{f_nf_k}=\beta_{f_ng_k}=\beta_{g_nf_k}=\beta_{g_ng_k}=\delta_{nk}$, for every $L$. So $g_n$ leaks into $f_n$
  with weight exactly 1. With two factors the main term is $\theta_{f_n}+\theta_{g_n}$, which is 0 for $\theta=(+1,-1)$,
  that is, for the coefficients of Step 5. With three factors the main term is $\theta_k$. So the two-factor argument breaks
  exactly at the coefficients of Theorem 5, and the third variable repairs it as claimed.

## 4. Computations rerun

**The constructor's scripts** (copies and outputs in `audit/rerun/`). All three outputs are identical to the stored ones
apart from the running times.

| Script | Result |
|---|---|
| `check_k2_counterexample.py` | "ALL EXACT CHECKS PASSED: True" ($L=3,4$ exact; larger $L$ sampled) |
| `sanity_check.py` | "ALL CHECKS PASSED: True" |
| `check_prop4.py` | ratios in (c) at least 1.372; in (d) 0.96, 1.53, 2.51, 4.48, 8.14 |

**My own checks**, written from the statements and not from the constructor's code. Each script in `audit/` has its output next
to it (`*_output.txt`). A second run of all of them gave identical outputs; the slowest takes about two minutes.

| Script | What it does | Result |
|---|---|---|
| `audit_thm5_exact.py` | $L=1,2,3$ in integers. Brute force over all pairs of points for the tensor, and over all sign vectors and all points for RS. No use of the identity in Step 5 or of the splitting in Step 4. Step 6 on two blocks. | all correct. $L=3$: 112 vectors in $U$, $p=7/8$, $\otimes^2$ constant $\ge7/5$, exact RS constant (real) $\sqrt2\cdot1792/1711\approx1.481$ |
| `audit_thm1_exact.py` | Attempt to break Theorem 1, exact arithmetic over $\mathbb Q(i)$: complex non-orthonormal systems with $N=2,3,4$, off-diagonal $\beta_{nk}$ up to 9 in modulus, leak in the two-factor pairing up to 81, also with $\epsilon=1$ so that $e_k$ is large (up to 33) | $\langle\mu,\psi_k^{\otimes3}\rangle=\theta_k-e_k$ exactly in all 6 runs; all bounds hold |
| `audit_thm1_on_thm5.py` | Theorem 1's construction with $\mu_4$ multipliers on the systems $L=1,2$; Lemma 2 by linear programming on 6 asymmetric complex systems | passes; the smallest $\kappa$ agrees with the dual value and is at most $\alpha$ in all 6 cases |
| `audit_thm1_on_thm5_L3.py` | The explicit family of §3.E on $L=3$ (14 functions, 896 points) | $\beta$ as stated, exactly; two-factor pairing 0 for the signs of Theorem 5; three-factor pairing $\theta_k-e_k$ with $e_k$ at most $7.3\cdot10^{-7}$ |
| `audit_consistency.py` | §3.E: existence of the points for **every** $\theta$, $L=3,4$, by exact convolution; the two averages in integers; $p$ and $N/t$ for $L\le12$ | $\otimes^3$ constant $\le4\sqrt2$ confirmed; $p\ge0.95$ in samples for $L=5,\dots,12$ except $0.94$ at $L=6$; $N/t=14.5$ at $L=12$, 51 at $L=16$ |

Remarks. (i) $L=1,2$ are degenerate ($U$ is the whole cube), and in `audit_thm1_on_thm5.py` the off-diagonal $\beta$
vanish, so that script does not test the leak; the other two do. (ii) The growth of the $\otimes^2$ constant rests on the
proof (Hoeffding and the union bound), not on computation. (iii) `explore_union.py` belongs to the side remark after F2,
not to the audit.

## 5. Literature check (22 December 2026)

> **Coordinator's note, 22 December 2026, 06:08 UTC. This section is out of date on the main point.** L. Eriksson,
> "Three Is the Sharp Tensor Threshold for Rademacher-Sidon Systems (Bourgain-Lewko Note p. 1349)", AIRR working paper
> ARR-2026-7PS6KN0T34826TC6, v1, deposited 15 December 2026, 16:11:59 UTC (not peer reviewed),
> https://airr.science/papers/ARR-2026-7PS6KN0T34826TC6/, proves both cases: S_k(a) >= gamma^3 A/(8 M^k) for every
> k >= 3, and one system with values in {-1, 1}, gamma = 7/64, whose tensor square is not Sidon (blocks of 2n functions
> with (2n)^{-1/2} <= inf S_2/A <= 72 n^{-1/2}). I read the theorem and the proof at the source. Reader X5 reported
> in an interim message that it had checked every step without finding a gap; it was stopped by the platform before it
> wrote its file. Priority is Eriksson's. The hunt's proof of 21 December was found without knowledge of it.

**No published or posted answer to either case found.**

Statements that the question is open, read at the source:

* Survey, Remark 10.5 (December 2016), for bounded orthonormal systems, randomly Sidon iff $\otimes^k$-Sidon for some or
  all $k\ge4$: "Here, the cases k = 2 and k = 3 remain open."
* Pisier's slides, Euler Institute, June 2016, after the same theorem: "Open question: What about k = 2 or k = 3 ?"
* Pisier's slides at "Recent Advances in Functional Analysis", 11–14 October 2018
  (https://www.math.kent.edu/~zvavitch/RAFA2018/info_about_talks_files/Pisier.pdf), again after the theorem for randomly
  Sidon systems: "Open question: What about k = 2 or k = 3 ?" This is the latest confirmation I found. `NOTE.md` mentions
  a 2018 talk without a reference; `CONSTRUCTOR.md` does not.

What I searched:

* OpenAlex, works citing BL (14), MRL (13), JFAA (1), the Survey (16) and three related papers of Pisier: 33 different
  works. Semantic Scholar citations of the first four. arXiv listing searches for "randomly Sidon", "Rademacher-Sidon",
  "Sidon orthonormal tensor", and Pisier's recent papers.
* Read or searched at the source, nothing on the question: Limonova–Malykhin–Temlyakov, arXiv:2402.00848 (uses only
  $\otimes^4$ as the known result); Talagrand's book (2021), §19.4 (only the $\psi_2$ case); Lewko, arXiv:2606.06669;
  Kazakova, arXiv:2605.01572; arXiv:2604.27181; Bakas, arXiv:2001.09368; Pisier, arXiv:1705.08680, 1706.03844, 1811.06571;
  Pisier–Roydor, arXiv:2610.21929; Kashin, Mat. Zametki 2024 (doi 10.4213/mzm14514); Astashkin, Izv. RAN 2017
  (doi 10.4213/im8468). (The arXiv items of 2026 are unrefereed.)
* Local data: Palomar registry (3,612 entries), Hexagon (7,130), arXiv metadata 1 November to 21 December 2026, openai/math
  (commit 25d68c0): nothing. The Palomar entry on the "Sidon decomposition problem" is a different question.

**How new is $k=3$?** I found no statement of it. It is, however, a short consequence of Pisier's own Remarks 1.13 and 2.5
(§3.A, second derivation), and an expert may call it an observation. The text should say so (F4). The counterexample for
$k=2$ has no precursor that I could find.

## 6. Verdict

* **Theorem 1 / Corollary 2: VALID WITH MINOR FIXES** (F1, F3, F4).
* **Theorem 5: VALID.** F2 concerns sentences in Corollaries 3 and 6 and in §6.

### Exact list of fixes

**F1 (needed for the match with BL's definition; add after Corollary 2 or after Theorem 1′).**

> *Remark (suprema over all points).* Bourgain–Lewko define both properties with the supremum over all points of $\Omega$.
> Theorem 1 holds in that form with the same constant. Let $\psi_1,\dots,\psi_N$ be defined everywhere with
> $|\psi_n|\le C'$ everywhere, let $\varphi_n$ be as in Theorem 1, and suppose
> $\sum|a_n|\le\alpha\,\mathbb E_\varepsilon\sup_\Omega|\sum\varepsilon_na_n\psi_n|$ for all $a$. Let $0<\delta<1/\alpha$. The
> vectors $(\psi_n(x))_{n\le N}$, $x\in\Omega$, form a bounded subset of $\mathbb C^N$, so there is a finite set
> $\Omega_\delta\subset\Omega$ such that every $x\in\Omega$ has an $x'\in\Omega_\delta$ with
> $\max_n|\psi_n(x)-\psi_n(x')|\le\delta$. Then
> $\sup_\Omega|\sum\varepsilon_na_n\psi_n|\le\max_{\Omega_\delta}|\sum\varepsilon_na_n\psi_n|+\delta\sum|a_n|$, so the
> restrictions of the $\psi_n$ to $\Omega_\delta$, with the uniform probability, are RS with constant
> $\alpha/(1-\alpha\delta)$. Theorem 1′ with $T_0=(\Omega,\mu)$, $\xi_n=\psi_n$ and $T_1=T_2=\Omega_\delta$ gives
> $\sum|a_k|\le8\alpha^4(1-\alpha\delta)^{-4}C'^3\sup_{\Omega^3}|\sum a_k\,\psi_k\otimes\psi_k\otimes\psi_k|$. Let
> $\delta\to0$. For the systems of Theorem 5 the two suprema coincide.

**F2 (wrong for the journal version; Corollary 3, the parenthesis; Corollary 6, last sentence; §6, last sentence of the
$k=2$ item; also the reference list).** The text says that Theorem 5 "answers Pisier's Remark 2.8 negatively". Remark 2.8 of
arXiv:1602.02430v6 is: "We do not know whether, in the situation of Theorem 2.7, $\otimes^4$-Sidon already implies
$\otimes^2$-Sidon." The published paper has no such remark. There, 2.8 is a corollary (the union of two Sidon systems is
$\otimes^4$-Sidon), and Remark 2.9 reads: "We do not know whether, in the situation of Corollary 2.8, the assumption already
implies $\otimes^2$-Sidon." Replace the sentence by:

> This answers negatively the question in Remark 2.8 of arXiv:1602.02430v6. The published version asks instead (Remark
> 2.9) whether the union of two Sidon systems is $\otimes^2$-Sidon. Theorem 5 does not settle that, because $(f_n)$ and
> $(g_n)$ are not Sidon with a constant independent of $L$.

The last clause is true: for a set $D\subset\mathbb Z_2^L$ of size about $N/t$ with distinct pair sums, the
coefficients $a_n=\sum_{d\in D}w_n(d)$ show that the Sidon constant of $(f_n)$ is at least of order $(N/\log N)^{1/4}$
(numbers in `audit_consistency.py`, part (c)).

*Side remark, a sketch only, not part of the claim and not checked by anybody else.* Theorem 5 is close to Pisier's published
question. Split $[N]$ at random into $A$ and $A^c$ and replace $t$ by $Ct$ in the definition of $U$. Symmetrisation and the
contraction principle bound $\sum_A|\hat\lambda(n)|-\sum_{A^c}|\hat\lambda(n)|$, in modulus, by a multiple of
$\sqrt{N\log N}$ for all signed measures $\lambda$ of norm 1 on $Y$. By minimax and random rounding, every sign pattern on $A$
and every sign pattern on $A^c$ then extends to an element of $U$. This makes each of $(f_n)_A$, $(f_n)_{A^c}$, $(g_n)_A$,
$(g_n)_{A^c}$ Sidon with constant $\sqrt2$ for real coefficients, so a union of **four** Sidon systems would fail
$\otimes^2$. The question for two stays open.

**F3 (wrong quotation; §5 last paragraph, `NOTE.md` §1, and the sheet P372 under "Most recent source confirming
openness"; P368 quotes the same sentence).** The sentence "While we cannot decide this for k = 2 or k = 3" in the
introduction of JFAA is about **unions of two mutually orthogonal Sidon systems**, not about RS systems. Cite instead the
Survey, Remark 10.5, and the slides of June 2016 and October 2018 (§5). It can be added that, for uniformly bounded
orthonormal systems, Corollary 2 settles the case $k=3$ of the question in JFAA, because the union of two Sidon systems is
RS.

**F4 (attribution; §2, after Corollary 2).** Replace "The implication (i) ⇒ (ii) is new" by: "I found no statement of (i) ⇒
(ii) in the literature. It is a short consequence of Pisier's Remarks 1.13 and 2.5, see §5."

**F5 (cosmetic).** In Lemma 3 the letters $\alpha,\beta$ denote subsets of $[N]$, while $\alpha$ is also the RS constant and
$\beta_{nk}$ the matrix of §3.2; rename the sets. The docstring of `check_k2_counterexample.py` refers to "section 5"; it
should be §4A. BL's "Theorem 4" and "Problems 27, 28" of the arXiv version are Theorem 1.4 and Problems 10.2, 10.3 in the
published version. The other numbers quoted from Pisier's arXiv version (Theorems 1.1, 1.10, 2.7, 5.7, Corollaries 1.11,
1.12, Remarks 1.13, 1.17, 2.4–2.6, Propositions 2.1, 2.3, 5.4) are the same in the published version.

**F6 (only if P372 is recorded as solved).** P368 lists the "Note added" question as "STILL OPEN", and "Our progress" of P369
says "Open: whether Rademacher–Sidon systems have Sidon two- or three-fold tensors". Both sentences must then be changed.

### The three most serious issues

1. **Supremum over all points (F1).** BL's definitions are pointwise and Theorem 1 is stated for essential suprema. The gap is
   closed by the remark in F1; without it the answer for $k=3$ is not literally about BL's definition.
2. **Pisier's Remark 2.8 (F2).** The claim to answer it is correct for the arXiv version only. The question in the published
   paper is about unions of two Sidon systems and is not answered for $\otimes^2$.
3. **Openness and credit (F3, F4).** The sentence quoted from JFAA is about another question, and the case $k=3$ is a short step
   from Pisier's own remarks. Both should be said openly.

### Is P372 fully answered?

Yes. For uniformly bounded orthonormal systems and complex coefficients, Rademacher-Sidon implies that the three-fold tensor is
Sidon and does not imply that the two-fold tensor is Sidon; F1 has to be added for the first statement to match the
definition of Bourgain–Lewko literally. Once F1–F4 are made, nothing in this audit stands against recording P372 as solved.

## 7. Limits of this audit

* The auditor is an AI, and the claim is AI-generated and unrefereed. The blind reconstruction is still to be done.
* (iv) ⇒ (i) of Corollary 2 (Slepian, Chevet) and "$\otimes^2$ does not imply Sidon" (which uses Talagrand's theorem through MRL
  Theorem 1.1) were read, not re-proved. Neither is needed for P372.
* Not accessible to me: Astashkin's book (2020), chapters 7 and 10, which cite these papers, and Pisier's home pages.
