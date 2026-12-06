# abghv-interp — AUDITOR1: hostile audit of `CONSTRUCTOR.md`

Role: HOSTILE AUDITOR, project BOURGAIN72. Written Sat 2026-12-05.
Object: `targets/abghv-interp/CONSTRUCTOR.md` (version last modified 21:35 UTC, unchanged during the audit).
Read: `PROTOCOL.md`, `CONSTRUCTOR.md` (all of it), `NOTE.md`, `STATUS.md`; ABGHV scans pp. 530–552
(`/agent/work/abghv/pg-03..25.png`); Vymenets pp. 130–133, 141, 142 (`vym-08..11.png`, `vymp-19.png`, `vym-20.png`) and
the p. 146 text layer (`vym_aa564.txt`). **Not read:** `KILLER.md` and the killer outputs, to keep the audit independent.
Scripts: `code/auditor1/a1_pair.py`, `a1_porosity.py`, `a1_certificate.py`, `a1_roots.py`, `a1_lp.py`. Raw outputs are in
`/agent/work/abghv/auditor1/`. All three constructor scripts were re-run. Their outputs are byte-identical to the
saved `/agent/work/abghv/constructor_*_out.txt`.

---------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| Lemma 1 (test pairs) | **VALID** | Re-derived line by line (§2). It bounds the same $b_0$ (and $b_1,b_2,\gamma_{\mathcal H_1}$) as in the conjecture. It is also implied by ABGHV's own duality (5), p. 544. |
| Prop 4.1 ($\Vert h_\alpha\Vert_1=2(\pi-\alpha)$) | **VALID** | Branch, boundary values, domination and positivity all check. The formula is numerically exact to 15 digits. |
| Theorem A (grids) | **VALID** | All bounds re-derived. Numerically $\operatorname{por}(E^{(N)})=\frac1{4N+2}$ exactly. |
| Theorem B (Cantor blocks) | **VALID WITH FIXES** (trivial) | One line in §8 reads "$c_*(C_\delta)=\frac{\delta(1-\delta)}5$". It must read "$\ge$" (M1). No bound changes. |
| Proposition C | **VALID** | |
| "Conjecture false" (Cor. 10.1) | **VALID** | It refutes the upper half of ABGHV §1.5.1 / §3.4 and Vymenets' $\gamma_{\mathcal H_1}$ conjecture. The sets lie in $S_0$ by [C1]. |
| Vymenets corollary (Lemma 10.2, Cor. 10.3) | **VALID** | $\gamma_{\mathcal H_1}\le\sqrt2\,\gamma_{A^1}$ re-derived. The constant depends only on the stated norm reading, and the disproof is insensitive to it. |
| Theorem D (exact porosity $1/n$, $b\gtrsim n^2$) | **VALID WITH FIXES** (trivial) | Same "$=$" → "$\ge$" in part (b) (M1). Porosity case analysis re-derived, and verified numerically. |
| Theorem E (sharp $2/\pi$ for roots of unity) | **VALID** | (a) holds for all four constants. (b) is proved for $b_2$. The upper bound transfers to $b_0,b_1$ only through the cited ABGHV (3), as tagged. Novelty of $2/\pi$ not checked (M7). |

**Fatal issues: none. Serious issues: none.** Nine minor issues are listed in §11. None affects any stated theorem.

---------------------------------------------------------------------------------------------------------------

## 1. Definitions against the scans (duty 1)

| Object | Source checked | CONSTRUCTOR §1 | Match |
|---|---|---|---|
| porosity | ABGHV p. 530: "any arc $I$ contains a subarc $J$ free of $E$ with $m(J)\ge cm(I)$; the maximal of such $c$, por($E$)" | (1.1), conventions paragraph | yes (inf over arcs = maximal $c$; open/closed and $I=\mathbb T$ immaterial, as argued) |
| $D_\tau$, $D_n$ | ABGHV (7), (8), p. 534 | 1.2 | yes |
| $\Vert f\Vert_{C^1(\mathbb T)}=\max(\vert f(1)\vert,\Vert D_\tau f\Vert)$ | ABGHV (9), p. 534 | 1.2 | yes |
| $\Vert u\Vert_{\mathcal H^1}=\max(\vert u(1)\vert,\Vert D_\tau u\Vert,\Vert D_nu\Vert)$ | ABGHV (10), p. 534 | 1.2 | yes |
| Jet norm $\inf\{\Vert f\Vert_{C^1}:x=(f\vert E,D_\tau f\vert E)\}$ | ABGHV 1.4.4, p. 538 | 1.2 | yes |
| $C^1(E)$ quotient norm | ABGHV 1.4.3, p. 538 ("taking infimum over all $F\in C^1$ agreeing with $\varphi$ on $E$") | 1.2 | yes |
| $\tau_0,\tau_1,\tau_2$, $S_k$ | ABGHV 0.3.1, p. 531 | 1.2 | yes |
| $b_k=\Vert\dot\tau_k^{-1}\Vert$ and the $b_2$ description | ABGHV 0.3.2, p. 531 | 1.2 | yes |
| (3) $b_0=b_1=b_2$ "(if the norms … are defined properly)", (4) $b_0\ge A\log(1/\operatorname{por})$, "whether the opposite estimate is true remains open" | ABGHV p. 532 | [C2], §10 | yes |
| conjugate $\frac1{2\pi}\,\mathrm{p.v.}\int f\cot\frac{\theta-\tau}2$, class $\mathcal A$ | ABGHV (5) and 0.4, p. 532; p. 534 | 1.3 | yes |
| Step, duality (5) | ABGHV 2.3.1, p. 542; p. 544 | 1.3 | yes (as quoted) |
| the conjecture | ABGHV p. 540 (§1.5.1): "We believe that $b_0(E)\asymp\log(1/\operatorname{por}(E))$"; p. 548 (§3.4): "looks very plausible: $b(E)\asymp\log[1/\operatorname{por}(E)]$ $(E\in S_0)$" | §0, §10.1 | yes |
| §0.3.2 question | ABGHV pp. 531–532: "find functions $\psi$ and $\Psi$ such that $\psi(\operatorname{por}E)\le c_k(E)\le\Psi(\operatorname{por}E)$, $\psi(\delta)\asymp\Psi(\delta)$" | §10.3 | yes |
| Vymenets' conjectures | [Vy] p. 131: "Мы предполагаем, что $\gamma_{\mathcal H_1}(E)\le C\log\frac1{\operatorname{por}E}$, $\gamma_{A^1}(E)\le C\frac1{\operatorname{por}E}$ с абсолютными постоянными $C$" | §10.1–10.2 | yes |
| $\gamma_{\mathcal H_1},\gamma_{A^1}$, $\mathcal H_1$, $\Vert G\Vert_{A^1}$ | [Vy] pp. 130–133, p. 146 | 1.4 | yes. The $C^1_{\mathbb C}$ norm is a stated reading (§1.4). |
| Sublemma 1 (Remark 4.3) | ABGHV pp. 548–549: $H=-2\pi i(\frac12-\frac1{1-z})G=\pi i\frac{1+z}{1-z}G$, same $\kappa$ and branch; $f_\alpha=-\frac\pi2\operatorname{ctg}\frac t2\,\ell$ with $\ell=2L_\alpha$; $\tilde f_\alpha=\pi^2\operatorname{ctg}\frac t2\chi_{\Gamma_\alpha}$; $c=2\int_0^\infty y^{-1}\log\vert\frac{y+1}{y-1}\vert dy$ | Remark 4.3 | yes ($f_\alpha=\pi^2h_\alpha$, and $c=\pi^2$) |

**Same $b$.** In Lemma 1, Step 1 needs only "datum norm $\le\Vert w\Vert_{C^1(\mathbb T)}$". This holds under exactly the norms above.
- $b_2$, $b_1$: by the quotient norm.
- $b_0$: by the Jet inf-norm with the product max-norm. It holds for any product norm with $\Vert(x,0)\Vert=\Vert x\Vert$.
- $\gamma_{\mathcal H_1}$: take $f_2=0$.

Step 3 uses only $\Vert D_\tau u\Vert_\infty,\Vert D_nu\Vert_\infty\le\Vert u\Vert_{\mathcal H^1}$, so it holds with or without the $|u(1)|$ term. Only ratios of $L^1$ norms occur, so $dt$ versus $dm$ is immaterial. Independently, ABGHV's own duality (5) on p. 544 says the least $c$ is $b_0(E)$. This is in the setting $|E|=0$, $1\in E$ of their §§1.4.4–2.5, which covers every set in Theorems A, B, D. With $h=h_{\gamma,\beta}$, $\tilde h=k_{\gamma,\beta}$ (Prop 4.1(v)) and $c'=0$, it yields exactly (3.1) for $b_0$. So for those sets the disproof does not even depend on the new elementary proof.

---------------------------------------------------------------------------------------------------------------

## 2. Lemma 1, re-derived (duty 2)

- **Datum norm.** $w\in C^1(\mathbb T)$ with $w(1)=0$ and $\Vert w'\Vert\le1$ gives $\Vert w\Vert_{C^1}\le1$, so each datum has norm $\le1$ (see §1).
- **$\int sw'=\int sD_\tau u$.** We have $\int_{\mathbb T}sw'=\sum_\ell s_\ell\int_\ell w'+\int_Es\,w'$, and the last term is $0$ because $s=0$ on $E$. So $|E|=0$ is not needed here. Dominated convergence applies since $|sw'|\le|s|\in L^1$. On each arc, $\int_\ell w'=w(b_\ell)-w(a_\ell)=u(b_\ell)-u(a_\ell)=\int_\ell D_\tau u$, because the endpoints lie in $E$, $u=w$ on $E$, and $u|_{\mathbb T}\in C^1$. If $E$ is a single point, $a_\ell=b_\ell$ and both sides vanish.
- **$\Phi=zG'=D_nu-iD_\tau u$.** Here $G'=u_x-iu_y$. With $\zeta=e^{i\theta}$, $\zeta(u_x-iu_y)=\nabla u\cdot\zeta+i(u_x\sin\theta-u_y\cos\theta)=D_nu-i\,D_\tau u$, because $D_\tau u=\nabla u\cdot i\zeta=-u_x\sin\theta+u_y\cos\theta$. Also $\Phi\in A$ (since $\nabla u\in C(\bar{\mathbb D})$) and $\Phi(0)=0$. Checked.
- **$\int k\chi=\int h\psi$.** The mean value property gives $\int F_r\Phi_r=2\pi F(0)\Phi(0)=0$. Passing to the limit uses (H) and the uniform continuity of $\Phi$. Then $\operatorname{Re}(F^*\Phi)=h\psi-k\chi$. The sign is irrelevant afterwards, since only absolute values are used.
- **Estimate.** $\int sw'=-\int s\chi=-\int(s-k)\chi-\int h\psi$, hence $|\int sw'|\le(\Vert s-k\Vert_1+\Vert h\Vert_1)\Vert u\Vert$.
- **Duality (Lemma 2.2).** The admissible $w'$ are exactly the continuous mean-zero $g$ with $|g|\le1$. Lemma 2.2's median construction plus Fejér smoothing (positive kernel, a.e. convergence) is correct.

Sanity checks: (i) $F\equiv ic$ gives $\min\le b\Vert s-c\Vert_1$, which is consistent with $b\ge1$. (ii) The primal LP in §10 never beats the Lemma 1 value.

## 3. Proposition 4.1, re-derived (duty 3)

- **Branch.** $\kappa_\alpha(0)=-e^{i\alpha}$ has $\operatorname{Im}<0$, so $\kappa_\alpha(\mathbb D)$ is the lower half-plane and $\arg\in(-\pi,0)$.
- **Near $z=1$.** $\kappa-1=(z-1)(1+e^{i\alpha})/(1-e^{i\alpha}z)$. On $|z-1|\le2\rho_0$ we get $|1-e^{i\alpha}z|\ge14\rho_0$, so $|\kappa-1|\le2/7$. There the branch equals the principal logarithm, and the singularity at $1$ is removable. Checked.
- **Value at 0.** $F_\alpha(0)=\frac i\pi\log(-e^{i\alpha})=\frac{\pi-\alpha}\pi$.
- **Boundary values.** $\kappa(e^{it})=-\sin\frac{t-\alpha}2/\sin\frac{t+\alpha}2$, which is $>0$ for $|t|<\alpha$ and $<0$ for $\alpha<|t|\le\pi$. Also $\frac{1+e^{it}}{1-e^{it}}=i\cot\frac t2$. So $F^*=h_\alpha+ik_\alpha$ exactly as stated.
- **Domination.** $|\sin\phi|\le|re^{i\phi}-1|\le2$ makes $M_\alpha$ a sum of integrable logarithmic singularities. It also has singularities at $t=\alpha\pm\pi$ (crude but harmless). Away from $z=1$, $|1+z|/|1-z|\le2/\rho_0$. Checked.
- **Positivity.** $\sin^2\frac{t+\alpha}2-\sin^2\frac{t-\alpha}2=\sin t\sin\alpha>0$ on $(0,\pi)$, so $h_\alpha\ge0$ and $h_\alpha$ is even.
- **Mass.** Dominated convergence plus the mean value property give $\int h_\alpha=2(\pi-\alpha)$.
- **Corollary 4.2.** The triangle inequality gives $\Vert h_{\gamma,\beta}\Vert_1\le2(\pi-\gamma)+2(\pi-\beta)<4\pi$.

Numerically (`a1_pair.py`, $r=1-10^{-14}$, 40-digit arithmetic for the boundary values, 25 digits for the integrals):
- The boundary values agree with the closed forms to relative error $\le3.3\cdot10^{-11}$.
- $F_\alpha(0)=(\pi-\alpha)/\pi$ to 15 digits for $\alpha\in\{10^{-4},0.05,0.5,1,2.9\}$.
- $\int h\cos mt=\int k\sin mt$ ($m\le6$) holds to $\le10^{-25}$ for four $(\gamma,\beta)$ pairs.
- $\int h_\alpha=2(\pi-\alpha)$ to 15 digits, and $h_\alpha\ge0$ on grids.
- $\Vert h_{\gamma,\beta}\Vert_1<4\pi$ in all cases. For small $\beta$ it equals $2(\pi-\gamma)+2(\pi-\beta)$ to 8 digits (e.g. $12.550663$ for $\beta=\pi/400$, $J=60$), so the bound (4.2) is essentially sharp.

## 4. Theorem 6.2 and the pattern constants (duty 4)

**Arcs.** The arcs inside $(\gamma,\beta)$ are exactly the scaled gaps, because the block endpoints $r2^{-j}$ lie in $E$ (since $1,2\in P$).

**Numerator.** Oddness gives $\min_c\Vert s-c\Vert_1=\Vert s\Vert_1$. Constant sign on each arc together with $|E|=0$ gives $\Vert s\Vert_1=\Vert k\Vert_1=4\log\frac{\sin(r/2)}{\sin(r2^{-J-1})}$, and this is $\ge4J\log2-0.1681$.

**Per-arc error.** $\frac{\sigma}2\cdot\frac{\sin(\sigma/2)}{\sin(r2^{-j-1}a)\sin(r2^{-j-1}b)}\le\frac{(b-a)^2}{\rho_j^2ab}$. This uses concavity on $[0,r2^{-j}]$, which is valid because the half-angles are $\le r2^{-j}$.

**Lemma 5.2(c).** $x/\sin x\le1+x^2/5$, $(x/\sin x)^2\le1+x^2/2$ and $(x/\sin x)^3\le1+x^2$ on $(0,1]$ are all correct. Then $\sum_j\rho_j^{-2}\le J+\frac16$.

**Refined bound (6.2).** Lemma 5.1(b) is correct: $\Vert g-\lambda\Vert_\infty\le\frac{\sigma^2}8\max|g''|$ and $\int|\lambda-\bar\lambda|=\frac\sigma4|\Delta g|$. Since $k''$ is decreasing, $\max_\ell k''\le4/(\rho_j^3r^32^{-3j}a^3)$.

**Limit $J\to\infty$.** Each finite-$J$ inequality is a valid bound on its own, so no interchange of limits is involved.

**Pattern constants.**
- $\Theta(P_N)=\frac1{2N}$ by telescoping. Exact fractions confirm it for $N\le32$.
- $\Theta_3(P_N)\le\frac3{8N^2}+\frac1{N^3}$. Confirmed.
- $\Theta(C_\delta)\le\sum\sigma^2=\frac{2\delta^2}{1+2\delta-\delta^2}$, with the geometric series checked. The true values are about half of the bound, e.g. $\Theta(C_{0.1})=0.00784$ versus $0.0168$.

Numerically (`a1_certificate.py`), with exact per-arc errors:
- The worst per-arc ratio exact/bound is $0.4773$–$0.5000$ for grids. For Cantor patterns it is $\le0.501$; there the tiny arcs use the rigorous Lemma 5.1(b) bound.
- The certified Lemma 1 ratio, with $\Vert h\Vert_1\le4\pi-2\gamma-2\beta$, exceeds both (6.1) and (6.2) for every tested $(N,J)$ and $(\delta,J)$.
- The $J\to\infty$ certificates are listed in §10.

## 5. Porosity (duty 5): Lemma 6.3, Theorem 6.4, Lemma 8.1, extremal arcs

**Lemma 6.3(a).** $j_0$ is chosen so that $2^{-j_0+1}\le v<2^{-j_0+2}$, giving $|B_{j_0}|>\lambda/4$.
- Case 1 ($u\le2^{-j_0}$): $B_{j_0}\subset K$, so $K$ contains a whole gap of $2^{-j_0}P$. This gap is free because other blocks meet $B_{j_0}$ only at endpoints, which lie in $2^{-j_0}P$.
- Case 2: one of $K\cap B_{j_0}$, $K\cap B_{j_0-1}$ has length $\ge\lambda/2$. On $B_0=[1,2]$ the interior is free, since $\hat E\subset[-1,1]$. On $B_j$, $j\ge1$, the definition of $\varpi$ applies.

Parts (b) and (c) follow. Theorem 6.4's connectivity argument (an arc from $|\theta|\le1$ to $|\theta|\ge2$ contains $\{1<\pm\theta<2\}$) is correct, since $|\theta|$ is continuous on $\mathbb T$.

**Lemma 8.1.** All four cases check. The minimality of $m$ gives $\ell_{m-1}>\frac45\lambda$, and $\delta(1-\delta)\le\frac14$ settles the final minimum. Two further observations by the auditor:
- **Upper bound (rigorous).** $K=[1+\ell_1-\ell_2-\delta\ell_2,\ 1+\ell_1+\delta\ell_2]$ is a stage-2 interval with two margins of length $\delta\ell_2$. It shows $\varpi(C_\delta)\le\frac\delta{1+2\delta}$.
- **Exact value (numerical).** The filled-model computation gives $\varpi(C_\delta)=\frac\delta{1+2\delta}$ exactly for $\delta=\frac12,0.4,\frac14$. This is $\ge\frac25\delta(1-\delta)$, as claimed.

**Trying to break the lower bounds.** `a1_porosity.py` computes porosity in two ways:
- *Points model.* Finite subsets give exact upper bounds on por.
- *Filled model.* Supersets in which the unresolved part is solid give lower bounds. Arcs dominated by artificial solid pieces are excluded.

The exact arc minimiser was self-tested against brute force on 60 random sets (difference $0$). Results:
- **Grids $N=1,\dots,32$:** lower bound = upper bound = $\frac1{4N+2}$, inside the claimed $[\frac1{8N},\frac1{4N+2}]$.
- **$E_\delta$, $\delta\in\{0.5,0.4,0.3,0.25\}$:** lower bound = upper bound = $\frac\delta6$, inside $[\frac{\delta(1-\delta)}{10},\frac\delta6]$.
- **Roots of unity $n\in\{3,8,13,40\}$:** $\frac1n$.
- **Theorem D sets** (grid variant $n=8,\dots,100$; Cantor variant $n=40,\dots,200$): $\frac1n$ exactly.

No violating arc was found. For small $\delta$ the filled model is uninformative: it prints 0.375 because the solid filter removes every small arc. There the analytic proof, re-derived above, carries the claim.

**Extremal arcs.**
- $\{|\theta|\le\frac12+\frac1{4N}\}$ gives $\frac{1/(4N)}{1+1/(2N)}=\frac1{4N+2}$.
- $\{|\theta|\le\frac34\}$ gives $\frac{\delta/4}{3/2}=\frac\delta6$. The block-2 gap $\delta/4$ and the end piece $\delta/4$ tie, and the block-1 internal gaps are $\frac{\delta(1-\delta)}4$.

Both are re-derived and correct.

## 6. Theorems A, B and Proposition C

- **A(ii).** $2\log2/\Theta=4N\log2$. Also $4\log2/(\Theta+2\Theta_3)\ge8N\log2/(1+\frac3{2N}+\frac4{N^2})$.
- **A(iii).** Uses $\operatorname{por}^{-1}\le8N$. Correct.
- **B(ii).** $2\log2/\Theta(C_\delta)\ge(1+2\delta-\delta^2)\log2/\delta^2$.
- **B(iii).** $\delta\le10\operatorname{por}/(1-\delta)$. Correct.
- **Prop C.** All arcs meeting $\{\gamma<|t|<\beta\}$ lie in it. The per-arc error is $\le\sigma^2/(\rho_*^2ab)$, so $\Vert s-k\Vert_1\le1.0877Q$. The triangle inequality handles the non-symmetric numerator. The final constants check: $2.912L-0.17\ge2.74L$, $4\pi+1.088\le13.66$, and $2.74/13.66>0.2$.
- **$\mathcal E_n$ special case.** $Q=4(1-\frac1{2I+1})<4$, and $2I+1\ge n/\pi-2\ge n/(3\pi)$ for $n\ge10$. Correct.

## 7. Consequences: Corollary 10.1, Proposition 1.1, Lemma 10.2, Corollary 10.3 (duty 7)

**Prop 1.1.** Correct. The two coordinates are independent, Tietze extension is norm-preserving, and both inequalities follow by the stated $\varepsilon$-argument.

**Cor 10.1.**
- $E^{(N)}\in S_0$ by [C1].
- $b_0/\log(1/\operatorname{por})\ge4N\log2/\log(8N)$.
- $M(\delta)\ge b_0(E_{20\delta})\ge\frac{\log2}{400}\delta^{-2}$, since $\operatorname{por}(E_{\delta'})\ge\delta'/20$ for $\delta'\le\frac12$.

**Lemma 10.2.**
1. The mean-zero modification of $f_2$ works: the Urysohn function vanishes on $E$, $|c|\le\varepsilon/(2\pi-\varepsilon)\le1$, and pointwise convex combinations keep $|\cdot|\le1$.
2. $F=f_1+ih$ has $|F(1)|=|f_1(1)|$ and $|F'|\le\sqrt2$.
3. For $G\in A^1$, $zG'=-i\,dG/d\tau$ on $\mathbb T$, so $u=\operatorname{Re}G\in\mathcal H_1$.
4. The polar Cauchy–Riemann equations give $D_nu=D_\tau\operatorname{Im}G$.
5. $\Vert u\Vert_{\mathcal H_1}\le\max(|G(1)|,\Vert dG/d\tau\Vert)$.

All correct.

**Cor 10.3.** $\gamma_{A^1}(E_\delta)\ge b_0(E_\delta)/\sqrt2\ge\frac{\log2}{\sqrt2\delta^2}$, which refutes $\gamma_{A^1}\le C/\operatorname{por}$. With any other reasonable $C^1_{\mathbb C}$ or $A^1$ norm the constant $\sqrt2$ changes by a bounded factor, and the refutation still holds.

## 8. Theorem D and Corollary 10.4 (duty 6, first half)

**$\operatorname{por}(\mathcal E_n)=\operatorname{por}(E^\sharp)\le\frac1n$.** Every free arc lies in a gap of $\mathcal E_n$, and long arcs have ratio tending to $1/n$.

**$\operatorname{por}(E^\sharp)\ge\frac1n$.** Re-derived case by case:
- (i) $I$ contains a clean gap: ratio $\ge\frac1n$.
- (ii) $I$ misses $\{|\theta|\le r\}$: $I$ holds at most one root, else it would contain a clean gap.
- (iii) $I$ meets $\{|\theta|\le r\}$ and contains no clean gap: then $I\subset(-\frac{4\pi}n,\frac{4\pi}n)$. If it reached $|\theta|\ge4\pi/n$ it would contain $(\pm\frac{2\pi}n,\pm\frac{4\pi}n)$, by connectivity of arcs.
  - If $v\ge\frac{2\pi}n$, the free piece $(r,\frac{2\pi}n)$ has length $\frac\pi n\ge\frac L8\ge\frac Ln$, since $n\ge8$.
  - Otherwise, either a free end piece of length $\ge r$ gives ratio $\ge\frac14$, or $I\subset(-2r,2r)$. In that last case Lemma 6.3(c) applies, because $E^\sharp\cap(-2r,2r)=\hat E_r(P)$. It gives ratio $\ge c_*/2\ge\frac1n$.

**Lower bound on $b$.** $E^\sharp\cap\{|\theta|\le r\}=E_r(P)$, since the only root there is $1$. Then Theorem 6.2 applies.
- (a) $c_*(P_N)=\frac1{4N}\ge\frac2n$ for $N=\lfloor n/8\rfloor$.
- (b) $\frac{\delta(1-\delta)}5\ge\frac2n$ for $\delta=\frac{20}n$, $n\ge40$, and $\Theta\le2\delta^2$. Here too the text writes "$c_*(C_\delta)=$" where only "$\ge$" holds (M1). It is harmless.

Numerically, the certified Lemma 1 ratio reaches the claimed bound at a finite $J$:
- grid variant, $n=8,16,40,64$: $J=23,49,124,200$;
- Cantor variant, $n=40,80,200,400$: $J=15,60,390,1595$.

**Cor 10.4.**
- $\Psi(1/n)\ge b_k(E^\sharp_n)\ge\frac{\log2}{400}n^2$ holds for all $k$ directly.
- $\psi(1/n)\le b_k(\mathcal E_n)$: Theorem E(b) for $k=2$, and [C2] for $k=0,1$.
- No monotonicity or regularity of $\psi,\Psi$ is used, so the "strongest sense" claim is justified.

Remark (M6): for $k=1$ one can avoid [C2]. The trivial inequalities $b_2\le b_1\le b_0$ hold under these norms, since the $b_0$ solution of the datum $(F|E,F'|E,0)$ lies in $\mathcal H^1_{0,n}$. Combined with [C3] they give $b_1(\mathcal E_n)\le b_0(\mathcal E_n)\le C_2\log(n+1)$, which suffices for Cor 10.4.

## 9. Theorem E (duty 6, second half)

**(a)**
- $F=\frac1{2\pi}\frac{1+rz}{1-rz}$ gives $h=P_r/2\pi$ with $\Vert h\Vert_1=1$, and $k=Q_r/2\pi$.
- $\int_0^\pi Q_r=2\log\frac{1+r}{1-r}$.
- $\frac{2n-K}K\ge\frac nK$.
- For odd $n$, the arc at $\pi$ has $s=0$ and loses $\le2\pi/n^2$.
- $\mathrm{TV}(k)=\frac{4r}{\pi(1-r^2)}$, so $\Vert s-k\Vert_1\le\frac{4}{K(2-K/n)}\le\frac{2.42}{\log n}$, using $K/n\le\frac{\log4}4$.
- The final algebra $\frac{(X-Y)X}{X+c}\ge X-Y-c$ needs $Y\ge0$, which holds for $n\ge4$.

The constants are $\frac2\pi\cdot2.42=1.5406\le1.55$, and $1.5406+2\pi/25\le1.8$ for odd $n\ge5$. All correct.

**(b)**
- The data reduction $|y_m|<1$, $\sum y_m=0$, the tents $\varphi_m$, $|g|<2$ and $U(\theta_m)=f_m$ are correct.
- Claim 1: $\hat g(k)=O(k^{-2})$ and $D_nu=\tilde g$ with multiplier $-i\operatorname{sgn}k$, the same as ABGHV (5).
- Near terms: the line Hilbert transform part is $2\mathcal H\Lambda((x-c_m)/w)$. By oddness and the monotonicity in Lemma 11.1, the total is $\le2[\mathcal H\Lambda(\frac1{\sqrt2})+\mathcal H\Lambda(1)+\mathcal H\Lambda(2)]=2.3378522$. The remainder is $\le\frac{24}{\pi n^2}$ by Lemma 11.2, using $|x-\tau|\le4w\le\pi$.
- Far terms: each far arc is assigned to the side where its centre lies within $\pi$. The circular distance is $\ge2iw$, because $(2i+1)w\le\pi$. Comparing the sum with an integral gives $\frac1\pi(1+\log\frac1{\sin w})$ per side.
- Constants: $\log\frac{x}{\sin x}|_{\pi/8}=0.025836$, $\frac2\pi(1-\log\pi+0.0259)=-0.075649$, $\frac{24}{64\pi}=0.119366$. Total $2.3818\le2.39$.

**(c)** follows from (a) and (b). The transfer to $b_0,b_1$ is honestly tagged as relying on [C2]. ABGHV themselves add "(if the norms in the respective spaces are defined properly)", and CONSTRUCTOR uses exactly ABGHV's norms.

Numerically (`a1_roots.py`):
- The periodic tent conjugate in Clausen closed form, $\tilde\varphi(x)=\frac2{\pi w}[2\mathrm{Cl}_2(x-c)-\mathrm{Cl}_2(x-c+w)-\mathrm{Cl}_2(x-c-w)]$, matches direct quadrature to 12 digits.
- $\mathcal H\Lambda(1/\sqrt2)=0.56109985234$, which is $<0.5611$ with margin $1.5\cdot10^{-7}$. Also $\mathcal H\Lambda(1)=2\log2/\pi$ and $\mathcal H\Lambda(2)=(3\log3-4\log2)/\pi$ exactly, and the derivative formula is confirmed.
- Lemma 11.2: the maximum is $2/\pi^2$, at $u=\pi$.
- $\sup_x\sum_m|\tilde\varphi_m(x)|=\frac2\pi\log n+1.0245$ for $n=8,\dots,4096$, against the proved $+2.39$. It is attained at the roots ($\varsigma=\pm1$). The near part is $\le1.9814$ and the far part is below its bound in every case.
- The exact (a)-ratios exceed the stated bound for even and odd $n\in\{4,5,8,9,16,17,64,65,256,257,1024,1025,16384,16385\}$. The constructor tested only even $n$.

---------------------------------------------------------------------------------------------------------------

## 10. Numerics summary

**Constructor scripts.** `check_pair.py`, `certificate_check.py` and `roots_check.py` were re-run, with byte-identical outputs. Their numbers support the text. The exceptions are M2–M4.

**Auditor scripts**, all independent of the constructor code:

| Script | What it checks | Result |
|---|---|---|
| `a1_pair.py` | Prop 4.1 at 40 digits; pairing identity; $\Vert h_{\gamma,\beta}\Vert_1$ | all exact (§3) |
| `a1_porosity.py` | exact arc minimisation, two-sided (points / filled models); $\varpi(C_\delta)$ | no violations; por values exact (§5) |
| `a1_certificate.py` | exact step errors; certified Lemma 1 ratios against (6.1)/(6.2); $\Theta$ with fractions | all bounds hold (§4) |
| `a1_roots.py` | Clausen-form tent conjugates; Lemma 11.1, 11.2; Claim 2; E(a) for odd and even $n$ | all bounds hold (§9) |
| `a1_lp.py` | primal LP: best degree-$K$ interpolant of the Lemma-1-extremal datum on $\mathcal E_n$ | between the bounds (below) |

**$J\to\infty$ certificates** $4\log2/e_\infty$, exact two-sided pair:
- grids $N=1,2,4,8,16$: $5.809$, $11.239$, $22.258$, $44.401$, $88.743$ (compare $8N\log2=5.545$, $11.090$, $22.181$, $44.361$, $88.723$);
- $E_\delta$, $\delta=0.5,0.25,0.1$: $20.96=5.24/\delta^2$, $68.65=4.29/\delta^2$, $353.9=3.54/\delta^2$.

**LP check on $\mathcal E_n$.** The best interpolant's norm, re-evaluated on a 16× finer grid, is $1.762$, $2.085$, $2.424$ for $n=8,16,32$. This lies between the Lemma 1 lower bounds $0.961$, $1.210$, $1.480$ and the Theorem E(b) upper bounds $3.714$, $4.155$, $4.596$. So the duality direction is consistent.

---------------------------------------------------------------------------------------------------------------

## 11. Issue list

**Fatal.** None.

**Serious.** None.

**Minor.**
- **M1 (wording; Theorem B and Theorem D(b)).** §8 says "So $c_*(C_\delta)=\frac{\delta(1-\delta)}5$", and the proof of Theorem D(b) repeats it. Lemma 8.1 gives only "$\ge$". In fact $\varpi(C_\delta)\le\frac\delta{1+2\delta}$ (explicit $K$ in §5), and numerically $\varpi=\frac\delta{1+2\delta}$, so $c_*(C_\delta)=\frac\delta4$ for $\delta\le\frac12$. Replace "$=$" by "$\ge$". Every use needs only "$\ge$". (Optional: proving $\varpi(C_\delta)\ge\delta/2$ for $\delta\le\frac12$ would improve Theorem B(i) to $\operatorname{por}(E_\delta)\ge\delta/8$. Numerically $\operatorname{por}(E_\delta)=\delta/6$.)
- **M2 (script and quote; §7).** The text says "$N=16$, $J=160$: certificate 31.2 versus bound 23.1". Both numbers come from `certificate_check.py`, which uses the superseded *one-sided* pair ($\Vert h\Vert=2(\pi-\gamma)$ plus the outer arc $4\log(1/\sin\frac12)$). Its "analytic bound" $(4J\log2-0.17)/(2\pi+2.95+(J+\frac1{15})/N)$ rests on $(x/\sin x)^2\le1+x^2/5$, which is false: at $x=\frac12$ the left side is $1.0877>1.05$. CONSTRUCTOR.md's (6.1) correctly uses $1+x^2/2$ and the sum $\frac16$. For the pair actually used in Theorem 6.2, (6.1) gives $19.64$, (6.2) gives $24.53$, and the exact two-sided certificate is $28.49$. The qualitative statement still holds. Not load-bearing.
- **M3 (overstatement; §7, STATUS 7.2).** "The exact certificate $1/e_\infty$ is $8N\log2$" and "to 4 digits" are true only asymptotically. The exact values are $5.809$ ($N=1$) versus $5.545$, and $11.239$ ($N=2$) versus $11.090$; agreement is to 4 digits only for large $N$. Also, STATUS's Cantor values (e.g. $1299.4$ at $\delta=0.05$) are slightly below the true limit ($\ge1303.8$). Harmless, since these are lower bounds.
- **M4 (cosmetic).** `roots_check.py` uses the constant $-1.57$ for even $n$, while Theorem E(a) states $-1.55$. Both are valid, since the proof gives $-1.5406$.
- **M5 (tight constant).** Lemma 11.1's $\mathcal H\Lambda(1/\sqrt2)<0.5611$ is true, but the margin is only $1.5\cdot10^{-7}$. The total $2.3380$ has margin $1.5\cdot10^{-4}$. Suggest stating $\mathcal H\Lambda(1/\sqrt2)=0.5610999$ or its closed form.
- **M6 (improvement; Cor 10.4, $k=1$).** As noted in §8, $b_1\le b_0$ plus [C3] removes the need for [C2] for $k=1$ as well.
- **M7 (unverified meta-claim; Theorem E).** "The constant $2/\pi$ is, to our knowledge, new." The auditor did no independent literature search beyond Vymenets and the STATUS survey. Not a mathematical issue.
- **M8 (notation; Lemma 10.2).** $\tilde f_2$ denotes a modified function, not the conjugate function of ABGHV (5). Rename it, e.g. $f_2^\circ$.
- **M9 (numerics method; §14).** Porosities of point truncations bound por(E) only from *above*, so by themselves they do not test the lower bounds. The filled-model computations in `a1_porosity.py` do, and they confirm them.
