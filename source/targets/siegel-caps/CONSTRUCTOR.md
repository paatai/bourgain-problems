# siegel-caps — CONSTRUCTOR report (pass 1)

Role: CONSTRUCTOR. First pass, written **without reading any KILLER\*/NUMERICS\* file**.

Sources (line numbers `l.NNN` refer to the TeX text files):
- **[BD20]** J. Bourgain, C. Demeter, *Three applications of the Siegel mass formula*, GAFA Seminar 2017–2019,
  LNM 2256 (2020), 99–111, arXiv:1811.12828 (`/agent/work/arxiv/txt/1811.12828v2.txt`).
  - Numbering: Proposition 1.1 = `propnondiv`, Proposition 1.2 = `thecaseofpdivisor`, Corollary 1.3 = `Con=2`,
    Corollary 1.4 = `Con=3`.
  - The conjecture is eq. (11) = `ababeq1` (§4, l.395–400).
- **[BD15]** J. Bourgain, C. Demeter, *New bounds for the discrete Fourier restriction to the sphere in 4D and 5D*,
  IMRN 2015, no. 11, 3150–3184, arXiv:1310.5244 (`/agent/work/arxiv/txt/1310.5244v1.txt`).
  - Numbering was computed from the arXiv v1 TeX, where all theorem-type environments share one counter per section:
    Theorem 4.1 = `nSiegel`, Proposition 4.2 = `propnondiv`, Lemma 4.4 = `lemma:Hensel`, Lemma 4.5 = `lemawooley`,
    Proposition 4.6 = `thecaseofpdivisor`, Proposition 4.9 = `propnondivfivedddd`, Proposition 4.10 =
    `Pr:divisorcasefived`.
  - [BD20] itself cites `propnondiv` as "Proposition 4.2 in [BoDe]", which is consistent.

Tags:
- **PROVED**: a complete proof is given in this file. This is a constructor claim; under PROTOCOL it counts as PROVED
  only after audit and blind reconstruction.
- **CITED**: a published theorem, with exact reference and checked hypotheses.
- **GAP**: a published argument that is incomplete as written.
- **FAILED**: a route that does not work.
- **NUMERICAL**: evidence only.
- **CONDITIONAL**: depends on something unproved. Nothing in this file is CONDITIONAL.

----------------------------------------------------------------------------------------------------------------------

## 0. Verdict, claims, ledger

### 0.1 Results

**Theorem A ($n=5$).**
- Statement: for every $\varepsilon>0$ there is $C_\varepsilon$ such that, for every integer $\lambda\ge1$,
$$N_5(\lambda):=\#\{(x^1,\dots,x^4)\in(\mathbb Z^5)^4:\ |x^i|^2=\lambda\ (\forall i),\ |x^i-x^j|<\lambda^{1/8}\ (\forall i\ne j)\}
\le C_\varepsilon\,\lambda^{3/2+\varepsilon}.$$
- This is [BD20, eq. (11)] for $n=5$.
- Tag: **PROVED, unconditionally modulo the CITED classical inputs of §1.5**, pending audit. These inputs are:
  - Siegel's mass formula for $(m,n)=(5,4)$ and $(5,2)$;
  - Lidl–Niederreiter point counts for quadrics over $\mathbb F_p$;
  - Banaszczyk's transference theorem;
  - decomposition of primes in quadratic fields;
  - the divisor bound;
  - Hermite and Smith normal forms over $\mathbb Z_p$.

  No step is conditional, and in my assessment no lemma is missing.
- Not needed for the proof: the exponent cannot be lowered, since the diagonal tuples alone give
  $N_5(\lambda)\ge r_5(\lambda)$, which is $\gg\lambda^{3/2}$ by the classical five-squares asymptotics.

**Theorem B ($n=4$, the check asked for).**
- Statement: $N_4(\lambda)\ll_\varepsilon\lambda^{1+\varepsilon}$, i.e. [BD20]'s $n=4$ theorem.
- Tag: **PROVED** (§10). The proof is short, uses Siegel only with $m=n+1=4$, has no CRT counting, and is complete at
  $p=2$.

**Repair of the published local-density input at $p=2$.**
- [BD15] Propositions 4.2 and 4.6 are proved there with Hensel/Wooley arguments that need a Jacobian that is nonzero
  modulo $p$. At $p=2$ that Jacobian vanishes identically. Tag: **GAP** (§1.4).
- Lemma 2 below (**PROVED**) gives the bounds needed at every prime, including $p=2$. It implies the $p=2$ cases of
  [BD20] Cor. 1.4, [BD20] Cor. 1.3, and [BD15] Prop. 4.10, with different constants.
- So the published $n=4$ statement holds: Lemma 2 repairs its $p=2$ input, and Theorem B (§10) reproves it.
- §10 is an independent proof that does not use [BD20]'s CRT count (l.440–445). I have not audited that count.
  The degenerate case that [BD20] "leave[s] to the reader" is also done in §10.

### 0.2 The five steps an auditor must check first

1. **Lemma 2(c)–(d), local densities via overlattices (§2.4–2.5).**
   - The reduction $\alpha_p(T)\le C_p\cdot\#\{\text{subgroups of }\mathbb Z_p^n/T\mathbb Z_p^n\}$, which uses:
     - the unique decomposition $X=YG$ (with $Y$ primitive and $G$ in Hermite normal form);
     - the Haar scaling $|\det G|_p^m$;
     - the index $[G^{-T}\mathrm{Sym}_n(\mathbb Z_p)G^{-1}:\mathrm{Sym}_n(\mathbb Z_p)]=|\det G|_p^{-(n+1)}$;
     - the integrality condition $TG^{-1}\in M_n(\mathbb Z_p)$.
   - The subgroup count with exponent $o_p(g_1(T))+o_p(g_3(T))$.
   - This basis-invariant form is what the whole argument rests on. The complement trick of §8.4 needs
     $g_1g_3$ of a block matrix $M\oplus(k)$, which a fixed-flag bound does not give.
2. **Lemma 2(a)–(b) and Theorem S (§1.2, §2.2–2.3).**
   - Hensel lifting for primitive solutions at odd $p$, the device $M_r$ for $p=2$, and the exact good-prime factors
     $(1-p^{-2})(1-p^{-4})$ and $1-p^{-4}$ (absolute convergence).
   - The hypotheses and uniformity of Siegel's formula for $(m,n)=(5,4)$ (the critical case $m=n+1$) and $(5,2)$.
3. **Core Lemma 4.4 in dimensions $d=3$ and $d=2$ (§4).**
   - The character identity, and $\Gamma_\xi^*=\mathbb Z^d+\mathbb Z\xi\subset M^{-1}\mathbb Z^d$.
   - The short-dual-vector dichotomy, which kills exactly the special plane.
   - Banaszczyk's theorem, the covering-radius/Voronoi count, and
     $\sum_\xi 1/\mathrm{ord}(\xi)\le g_{d-1}(M)\,d(s_d)$.
4. **Flag switching and Step D (§5–§6).**
   - The three special-plane minors are $\pm\det T\cdot(T^{-1})_{1k}$, and they vanish together only if
     $a_2=a_3=a_4=0$.
   - The two special lines $c=2b$ and $c=2a$ of the $2$D count are incompatible with positive definiteness.
   - The scaling $t\mid g_1(M)\Rightarrow M=tM_0$.
5. **Degenerate configurations (§8).**
   - The complement trick:
     - injectivity;
     - $k\le\frac2{\sqrt3}\sqrt{\det M}$ via $\operatorname{covol}(\mathbb Z^5\cap V^\perp)=\operatorname{covol}(\mathbb Z^5\cap V)$;
     - $g_3(M\oplus k)=g_2(M)\gcd(\det M/g_2(M),k)$.
   - The circle lemma (reduction to $X^2+\Delta Y^2=\alpha N_0\le3072\lambda^6$).
   - Jarník-type coplanarity in $81$ sub-caps (tetrahedron volume $\le\pi/512<1/6$).
   - Pairs via Siegel $(5,2)$.
   - The coincidence identity $N_5=T_4+6T_3+7T_2+T_1$.

### 0.3 Claim ledger

| id | statement | tag | where |
|---|---|---|---|
| S | Siegel upper bound $A(I_m,T)\le C\det(T)^{(m-n-1)/2}\prod_p\alpha_p$, for $(m,n)\in\{(5,4),(5,2),(4,3)\}$ | CITED | §1.2 |
| BD-gap | [BD15] Props 4.2 and 4.6 (hence 4.9, 4.10 and [BD20] Cors 1.3, 1.4): proof incomplete at $p=2$ | GAP (statements true; repaired by L2) | §1.4 |
| L2(a) | primitive solutions: $P_r(S)\le C_pp^{rD}$ for all $S$, all $p$ (including $p=2$), $r\ge3$ | PROVED | §2.2 |
| L2(b) | $p\nmid2\det T$: $\alpha_p=(1-p^{-2})(1-p^{-4})$, $1-p^{-4}$, $(1-p^{-2})^2$ | PROVED from CITED [LN] | §2.3 |
| L2(c) | $\alpha_p(T)\le C_p\,s_p(T)$, where $s_p$ = number of subgroups of $\mathbb Z_p^n/T\mathbb Z_p^n$ | PROVED | §2.4 |
| L2(d) | $s_p\le(1+e)^np^{\Phi_n}$, with $\Phi_4=o_p(g_1)+o_p(g_3)$, $\Phi_3=o_p(g_2)$, $\Phi_2=o_p(g_1)$ | PROVED | §2.5 |
| C2.6 | $A(I_5,T)\lesssim_\varepsilon\det^\varepsilon g_1g_3$ ($n=4$); $A(I_5,T)\lesssim\det^{1+\varepsilon}g_1$ ($n=2$); $A(I_4,T)\lesssim\det^\varepsilon g_2$ ($n=3$) | PROVED from S | §2.6 |
| G | Gram reduction, coincidence identity, ranges, count $\le125L^6<2\rho^{12}$ | PROVED | §3 |
| CL | Core Lemma ($d=2,3$): off the special hyperplane, the gcd sum is $\le C_dR^dg_{d-1}(M)d(\det M)$ | PROVED from CITED [Ba] | §4 |
| FS | flag switching: some flag $A\ni1$ is off its special plane | PROVED | §5 |
| D | $\sum_{\mathcal M}g_2\lesssim\lambda^{\varepsilon}L^3$ and $\sum_{\mathcal M}g_1g_2\lesssim\lambda^{\varepsilon}L^3$ | PROVED | §6 |
| ND | nondegenerate $4$-tuples $\lesssim\lambda^{\varepsilon}L^6$ | PROVED | §7 |
| DG | singles, pairs, triples (rank 2 and 3), $4$-tuples of rank 2 and 3, circle lemma | PROVED | §8 |
| A | Theorem A | PROVED (mod CITED) | §9 |
| B | Theorem B | PROVED (mod CITED) | §10 |
| F-flag | a fixed-flag local bound (as in STATUS §6 Step A) applied to block matrices $M\oplus(k)$ | FAILED (loses a factor $\det M/g_3$); replaced by L2 | §8.4 |
| F-(5,3) | Siegel with $m=n+2$ for triples (STATUS §6 Step F1) | avoided (not needed; its density extension is unwritten there) | §8.4 |
| NUM | exact checks of L2(a), L2(c), L2(d), CL, C2.6 | NUMERICAL | §12 |

### 0.4 What changed relative to the candidate proof in STATUS.md §6

- **Step A.**
  - Before: the fixed-flag bound $g_1(M_A)g^{(A)}$, taken from [BD15] Prop. 4.10, whose $p=2$ case is not proved
    there.
  - Now: the invariant bound $g_1(T)g_3(T)$ (Cor. 2.6), proved at all primes. It implies Step A, because
    $g_1(T)\mid g_1(M_A)$ and $g_3(T)\mid g^{(A)}$.
- **Step C.** Unchanged in substance; written for a general radius $R$ and in both dimensions $d=2,3$.
- **Step D.** The unweighted sum no longer reuses [BD20]'s CRT count ("within at most 2 values"). It is a
  consequence of the $2$D core lemma plus switching between two special lines (§6).
- **Step F1 (triples).**
  - Before: Siegel with $m=n+2$, i.e. $(5,3)$. That product converges only conditionally, and STATUS left the
    density extension unwritten.
  - Now: a **complement vector** turns a triple into a nondegenerate $5\times4$ representation of $M\oplus(k)$, and
    Cor. 2.6(i) is applied. Only $m=n+1$ and $m=n+3$ are used.
- **Pairs.** Siegel $(5,2)$ with Cor. 2.6(ii).
- **Circle bound.** Asserted in STATUS; proved here (Lemma 8.3).

----------------------------------------------------------------------------------------------------------------------

## 1. Notation and cited inputs

### 1.1 Notation

- **Elementary divisors and divisor functions.**
  - For a prime $p$ and $0\ne N\in\mathbb Z$, $o_p(N)$ is the exponent of $p$ in $N$.
  - $d(N)$ is the number of divisors and $\omega(N)$ the number of prime factors; $2^{\omega(N)}\le d(N)$, and
    $d(N)\le C_\varepsilon N^\varepsilon$.
  - For an integer matrix $T$, $g_k(T)$ is the gcd of all $k\times k$ minors (the $k$-th determinantal divisor).
  - For $T\in\mathrm{Sym}_n(\mathbb Z)$ with $\det T\ne0$ and a prime $p$, let $p^{e_1},\dots,p^{e_n}$ with
    $e_1\le\dots\le e_n$ be the elementary divisors of $T$ over $\mathbb Z_p$ (Smith normal form $T=U\,\mathrm{diag}(p^{e_j})\,V$,
    $U,V\in GL_n(\mathbb Z_p)$). Then $e:=\sum e_j=o_p(\det T)$, and $o_p(g_k(T))=E_k:=e_1+\dots+e_k$ (CITED: invariance of
    determinantal divisors; standard).
- **Representation numbers and local densities.**
  - $A(S,T)=\#\{X\in M_{m\times n}(\mathbb Z):X^TSX=T\}$.
  - Set $D=D(m,n)=mn-\tfrac{n(n+1)}2$, so $D(5,4)=10$, $D(5,2)=7$, $D(4,3)=6$.
  - $N_r(T)=\#\{X\in M_{m\times n}(\mathbb Z/p^r):X^TX\equiv T \pmod{p^r}\}$, and
    $\alpha_p(T)=\nu_p(I_m,T)=\lim_r p^{-rD}N_r(T)$.
  - $X\in M_{m\times n}(\mathbb Z_p)$ (or modulo $p^r$) is **primitive** if $X\bmod p$ has rank $n$.
- **The sphere and the cap scale.**
  - $F=F_{5,\lambda}=\{x\in\mathbb Z^5:|x|^2=\lambda\}$.
  - $\rho=\lambda^{1/8}$ and $L=\rho^2/2=\lambda^{1/4}/2$. Note $\rho^{12}=\lambda^{3/2}$ and $L^6=\lambda^{3/2}/64$.
- **Families of Gram matrices** ($a,b,a_i$ integers in $[1,L)$, off-diagonal entries integers in $(-2L,2L)$):
$$M(a,b,c)=\begin{pmatrix}\lambda&-a&-b\\-a&2a&c\\-b&c&2b\end{pmatrix},\qquad
\mathcal M(\lambda,L)=\{M(a,b,c)\ \text{positive definite}:1\le a,b<L,\ |c|<2L\},$$
$$\mathcal B(L)=\{(-a,g,g')\in\mathbb Z^3:1\le a<L,\ |g|,|g'|<2L\},$$
$$\mathcal T(\lambda,L)=\Big\{T=\begin{pmatrix}\lambda&-a^T\\-a&G\end{pmatrix}\ \text{positive definite}:\ a\in\mathbb Z^3,\ 1\le a_i<L,\ G\in\mathrm{Sym}_3(\mathbb Z),\ G_{ii}=2a_i,\ |G_{ij}|<2L\Big\}.$$
  Rows and columns of $T$ are indexed $1,2,3,4$, with $a=(a_2,a_3,a_4)$.
- **Constants.** "$X\lesssim_\varepsilon Y$" means $X\le C_\varepsilon Y$ with $C_\varepsilon$ depending only on $\varepsilon$.
  $\lambda^{O(\varepsilon)}$ means $\lambda^{c\varepsilon}$ for an absolute $c$.

### 1.2 Siegel's mass formula (Theorem S)  [CITED]

Verbatim, as recalled in [BD15] §4 (l.378–401):
> "More precisely, we will use the formula on page 10, case (i) from Lecture No. 2, which is proved in Lecture No. 6.
> Let $m\ge n+1$ and let $\gamma\in M_{m,m}(\Z)$ and $\Lambda\in M_{n,n}(\Z)$ be two positive definite matrices with
> integer entries. Denote by $A(\gamma,\Lambda)$ the number of solutions $\L\in M_{m,n}(\Z)$ for
> $\L^*\gamma\L=\Lambda.$ Then Siegel's mass formula asserts that
> $[\sum_{i=1}^h\frac{A(\gamma_i,\Lambda)}{A(\gamma_i,\gamma_i)}][\sum_{i=1}^h\frac1{A(\gamma_i,\gamma_i)}]^{-1}=
> C_{n,m,\gamma}A_0(\gamma,\Lambda)\prod_{p\text{ prime}}\nu_p(\gamma,\Lambda).$
> Here $h$ is the number of classes in the genus of $\gamma$ and $\gamma_i$ is a (any) representative for its class. On
> pages 9 and 10 of \cite{Si} it is stated that
> $\nu_p(\gamma,\Lambda)=\lim_{r\to\infty}\frac1{p^{r(mn-\frac{n(n+1)}{2})}}|\{\L\in M_{m,n}(\Z_{p^r}):\;\L^*\L\equiv \Lambda \mod p^r\}|,$
> while the computations on page 41 in \cite{Si} show that
> $A_0(\gamma,\Lambda)=K_{n,m}(\det(\gamma))^{-n/2}(\det(\Lambda))^{\frac{m-n-1}{2}}.$
> As $A(\gamma,\Lambda)=A(\gamma_i,\Lambda)$ for some $1\le i\le h$, we immediately get
> $A(\gamma,\Lambda)\lesssim_{n,m,\gamma} (\det(\Lambda))^{\frac{m-n-1}{2}}\prod_{p\text{ prime}}\nu_p(\gamma,\Lambda).$"

[BD20] l.70–81 states the same bound. ([BD15]'s display of $\nu_p$ writes $\L^*\L$; it is meant for $\gamma=I_m$,
which is the only case used.)

**Theorem S (the form used).** Let $(m,n)\in\{(5,4),(5,2),(4,3)\}$. There is $C_{m,n}$ such that for every positive
definite $T\in\mathrm{Sym}_n(\mathbb Z)$,
$$A(I_m,T)\le C_{m,n}\,\det(T)^{\frac{m-n-1}2}\prod_p\alpha_p(T).$$

References and remarks:
- **References.**
  - C. L. Siegel, *Lectures on the analytical theory of quadratic forms* (IAS 1934–35, revised 1949), Lecture 2,
    p. 10, case (i), proved in Lecture 6, as quoted above.
  - Original: C. L. Siegel, *Über die analytische Theorie der quadratischen Formen*, Ann. of Math. 36 (1935),
    527–606, Hauptsatz. Its factor $\varepsilon=\frac12$ in the case $m=n+1$ is absorbed into $C_{m,n}$.
  - Modern: Y. Kitaoka, *Arithmetic of Quadratic Forms*, Cambridge Tracts 106 (1993), §6.8 (Siegel's main theorem;
    I have not re-checked the theorem number in the printed book).
- **Hypotheses checked.** $m\ge n+1$; $S=I_m$ and $T$ are positive definite and integral.
- **Uniformity in $T$.** The formula holds for every positive definite $T$, with a constant depending only on
  $(m,n,I_m)$. The upper bound uses only the trivial inequality
  $A(I_m,T)/A(I_m,I_m)\le\sum_iA(\gamma_i,T)/A(\gamma_i,\gamma_i)$. For $m\le8$ the genus of $I_m$ has one class, so
  equality holds; that is not needed.
- **Convergence.** In the three cases used, $\prod_p\alpha_p$ converges absolutely: for $p\nmid2\det T$ the factor is
  $1+O(p^{-2})$, by Lemma 2(b). By contrast, the case $m=n+2$ (used in STATUS §6 for triples) has good factors
  $(1-p^{-4})(1+\chi(p)/p)$ with $\chi$ a quadratic character, and converges only conditionally. **We never use
  $m=n+2$.**
- **Normalization at $p=2$.** Siegel's own definition of the $2$-adic density may impose the diagonal congruences
  modulo $2^{r+1}$ ("even" normalization). Write $N'_r$ for that count. Then $N'_r\le N_r$ and
  $N_{r+1}\le2^{mn}N'_r$, because for $r\ge1$ the diagonal of $X^TX$ modulo $2^{r+1}$ depends only on $X\bmod2^r$. So
  the two normalized limits agree up to a factor in $[2^{D-mn},1]$, and every statement below is unaffected up to
  constants.

### 1.3 The local density propositions of Bourgain–Demeter, quoted exactly  [CITED; see §1.4 for the $p=2$ status]

**[BD15] Proposition 4.2** (`propnondiv`, l.410–415):
> "Assume $p$ is not a factor of $\det (\Lambda)$. Then $$\nu_p(I_{n+1},\Lambda)\le 1+\frac{C}{p^2},$$ where $C$ is
> independent of $p,\Lambda.$"

**[BD15] Lemma 4.5** (Wooley, `lemawooley`, l.502–509):
> "Let $f_1,\ldots,f_d\in\Z[X_1,\ldots,X_d]$ be polynomials of degrees $k_1,\ldots,k_d$ and set
> $J({\bf X})=\det (\frac{\partial f_j}{\partial X_i}({\bf X}))_{1\le i,j\le d}.$ Then the number of solutions
> ${\bf X}\in(\Z_{p^r})^d$ of $f_j({\bf X})\equiv 0\mod p^r,\;\;1\le j\le d$ for which $J({\bf X})\not\equiv 0\mod p$
> is at most $k_1k_2\ldots k_d$."

**[BD15] Proposition 4.6** (`thecaseofpdivisor`, l.517–523; repeated as [BD20] Prop. 1.2):
> "Let $\Lambda\in M_{n,n}(\Z)$ be a positive definite matrix and let $p|\det(\Lambda)$. Then
> $$\nu_p(I_{n+1},\Lambda)\lesssim \sum_{0\le l_i:1\le i\le n\atop{l_1+l_2+\ldots+l_n\le o_p(\det(\Lambda))}}p^{\beta_2(l_1,\ldots,l_n)+\ldots+\beta_n(l_1,\ldots,l_n)},$$
> where $\beta_i=\beta_i(l_1,\ldots,l_n)$ satisfies
> $$\beta_i=\min\{(i-1)l_i,(i-2)l_i+\min_{|A|=1}o_p(\mu_{\{1\},A})-l_1,(i-3)l_i+\min_{|A|=2}o_p(\mu_{\{1,2\},A})-l_1-l_2,\ldots,$$$$\ldots,\min_{|A|=i-1}o_p(\mu_{\{1,2,\ldots,i-1\},A})-l_1-l_2-\ldots-l_{i-1}\}$$"

Here $\mu_{A,B}=\det((\Lambda_{i,j})_{i\in A,j\in B})$.

**[BD15] Proposition 4.10** (`Pr:divisorcasefived`, l.770–777, for the specific 5D matrices $\Lambda_{a,b,c,d}$):
> "Also, by using the bounds $$\beta_2\le l_2$$ $$\beta_3\le l_3+\min_{|A|=1}o_p(\mu_{\{1\},A})-l_1$$
> $$\beta_4\le \min_{|A|=3}o_p(\mu_{\{1,2,3\},A})-l_1-l_2-l_3$$ in Proposition \ref{thecaseofpdivisor}, and by
> permuting indices we get [...] Assume $\Lambda:=\Lambda_{a,b,c,d}$ is nonsingular and $p|\det(\Lambda)$. Then
> $$\nu_p\lesssim o_p(\det(\Lambda))^3p^{\min_{1\le i,j\le 4\atop{A,B\subset\{1,2,3,4\}\atop{i\in A,|A|=|B|=3}}}(o_p(\Lambda_{i,j})+o_p(\mu_{A,B}))}.$$"

**[BD20] Proposition 1.1** (l.85–97):
> "We recall the following estimate (Proposition 5.6.2. (ii) in \cite{Yoshi}), see also Proposition 4.2 in \cite{BoDe}.
> [...] We have $$\prod_{p\nmid\det (\Lambda)}\nu_p(I_{n+1},\Lambda)\lesssim 1,$$ with some universal implicit
> constant."

Here [Yoshi] is Kitaoka's book.

**[BD20] Corollary 1.4** (`Con=3`, l.155–163):
> "Let $\Lambda\in M_{3,3}(\Z)$ be a positive definite matrix. Then
> $$A(I_{4},\Lambda)\lesssim_\epsilon (\det(\Lambda))^{\epsilon}\gcd(\Lambda_{A,B}:\;A,B\subset\{1,2,3\},\;|A|=|B|=2).$$
> Proof. Use the bound $$\beta_2(l_1,l_2,l_3)\le l_2$$ and $$\beta_3(l_1,l_2,l_3)\le \min_{|A|=2}o_p(\mu_{\{1,2\},A})-l_1-l_2$$
> (and its symmetric versions). The rest is the same as in Corollary \ref{Con=2}."

[BD20] Corollary 1.3 (l.136–153) is the same statement for $n=2$ with $\gcd(\Lambda_{1,1},\Lambda_{1,2},\Lambda_{2,2})$.

### 1.4 The $p=2$ status of these proofs  [GAP]

1. **Prop. 4.2 at $p=2$.** The proof of [BD15] Prop. 4.2 (l.486–489) asserts:
   > "This implies that the rank of the $\frac{n(n+1)}{2}\times n(n+1)$ matrix $M(\x^1_0,\ldots,\x^n_0)$ whose entries
   > are the partial derivatives [...] of the functions $\x^i\cdot\x^j$ [...] is maximal (it equals $\frac{n(n+1)}{2}$)."

   - It then applies Hensel's lemma (Lemma 4.4), which requires $J\not\equiv0\bmod p$.
   - At $p=2$: $\partial(x^i\cdot x^i)/\partial x^i_k=2x^i_k\equiv0$, and $\partial(x^i\cdot x^i)/\partial x^j_k=0$ for
     $j\ne i$. So $n$ rows of the Jacobian vanish modulo $2$, its rank modulo $2$ is at most $n(n-1)/2$, and the claim
     is **false at $p=2$**.
   - The counting lemma used for $r=1$ (Cassels' exercise, Legendre symbols) is also stated only for odd $p$.
   - What survives: the conclusion "$\nu_2\le$ const" is true (Lemma 2 with $e=0$ gives $\nu_2\le C_2$), but the
     published proof does not cover $p=2$.
2. **Prop. 4.6 at $p=2$.** The first step of the proof of [BD15] Prop. 4.6 (l.528–531) counts the non-degenerate
   solutions by Wooley's lemma, which requires $J\not\equiv0\bmod p$.
   - For the same reason, $J\equiv0\bmod2$ identically, so the bound $O(p^{n(n+1)r/2})$ for non-degenerate solutions
     is **unproved at $p=2$**.
   - The later stages are only sketched: "It is now clear how to complete the remaining stages of the reduction."
     (l.644).
3. **Consequences.** The following use 4.2 and 4.6 at $p=2$:
   - [BD20] Cor. 1.3 and Cor. 1.4, and hence the published $n=4$ case of eq. (11);
   - [BD15] Props 4.9–4.10, and hence [BD15] Thm 4.1(b).

   **Repair:** Lemma 2 below proves, for every $p$ including $2$:
   - the Cor. 1.4 bound ($A(I_4,T)\lesssim\det^\varepsilon g_2(T)$);
   - the Cor. 1.3 bound (§2.7);
   - a bound at least as strong as Prop. 4.10, since $o_p(g_1)\le o_p(\Lambda_{ij})$ and $o_p(g_3)\le o_p(\mu_{A,B})$
     for all $i,j,A,B$.

   I have not re-audited the remainder of [BD15] Thm 4.1(b).

### 1.5 Other cited inputs  [CITED]

- **[LN]** R. Lidl, H. Niederreiter, *Finite Fields*, Thms 6.26 and 6.27 ($q$ odd, $f$ a nondegenerate quadratic form
  in $l$ variables with determinant $\Delta$, $\eta$ the quadratic character).
  - $l$ even: $N(f=b)=q^{l-1}+v(b)q^{(l-2)/2}\eta((-1)^{l/2}\Delta)$, with $v(b)=-1$ for $b\ne0$ and $v(0)=q-1$.
  - $l$ odd: $N(f=b)=q^{l-1}+q^{(l-1)/2}\eta((-1)^{(l-1)/2}b\Delta)$ for $b\ne0$.

  Used only in Lemma 2(b), with $q=p$.
- **[Ba]** W. Banaszczyk, *New bounds in some transference theorems in the geometry of numbers*, Math. Ann. 296 (1993),
  625–635: for every lattice $\Gamma\subset\mathbb R^d$ and $1\le i\le d$, $1\le\lambda_i(\Gamma)\lambda_{d-i+1}(\Gamma^*)\le d$.
  - Used with $i=1$.
  - Any bound $\lambda_1(\Gamma^*)\lambda_d(\Gamma)\le c_d$ suffices (Mahler's classical $c_d=d!$ would do) and only
    changes $C_d$.
- **[NT]** Quadratic fields: in an imaginary quadratic field $K$, $\mathcal O_K$ is a Dedekind domain, $|\mathcal O_K^\times|\le6$,
  and each rational prime splits, is inert, or ramifies (fundamental identity $\sum e_if_i=2$; e.g. Neukirch,
  *Algebraic Number Theory*, Ch. I §8).
- **[HNF/SNF]** Hermite and Smith normal forms over the discrete valuation ring $\mathbb Z_p$ (standard).
- **[Div]** $d(N)\le C_\varepsilon N^\varepsilon$ (Hardy–Wright, Thm 315).
- **Elementary facts, proved inline:**
  - two-dimensional Lagrange reduction: a rank-2 lattice has a basis $v_1,v_2$ with $|v_1|=\lambda_1$, $|v_2|=\lambda_2$,
    $|v_1\cdot v_2|\le|v_1|^2/2$;
  - Archimedes: a spherical cap of chordal radius $s\le2R$ on a $2$-sphere of radius $R$ has area $\pi s^2$;
  - Haar measure scaling on $\mathbb Z_p^N$: a $\mathbb Z_p$-linear injection $\phi$ multiplies measure by
    $|\det\phi|_p$.

----------------------------------------------------------------------------------------------------------------------

## 2. Local densities at all primes (Lemma 2)  [PROVED]

**Lemma 2.** Let $(m,n)\in\{(5,4),(5,2),(4,3)\}$, $D=mn-\frac{n(n+1)}2$, let $T\in\mathrm{Sym}_n(\mathbb Z)$ with $\det T\ne0$,
let $p$ be prime, $e=o_p(\det T)$, and let $e_1\le\dots\le e_n$ be the $p$-adic elementary divisor exponents of $T$.
For $S\in\mathrm{Sym}_n(\mathbb Z_p)$ let $P_r(S)=\#\{Y\in M_{m\times n}(\mathbb Z/p^r)\ \text{primitive}:Y^TY\equiv S\pmod{p^r}\}$.

- **(a) Primitive solutions.** For every $S$ and every $r\ge3$, $P_r(S)\le C_p\,p^{rD}$, where
  - $C_p=2^{n+1}$ if $p$ is odd and $m=n+1$;
  - $C_p=4$ if $p$ is odd and $(m,n)=(5,2)$;
  - $C_2=2^{\,n+2mn-2D}$, which is $2^{24}$, $2^{8}$, $2^{15}$ for $(5,4)$, $(5,2)$, $(4,3)$.

  For odd $p$ the bound holds for all $r\ge1$.
- **(b) Good primes.** If $p\nmid2\det T$, then $\alpha_p(T)$ equals $(1-p^{-2})(1-p^{-4})$, $1-p^{-4}$,
  $(1-p^{-2})^2$ respectively. In particular $\alpha_p(T)<1$.
- **(c) Reduction.** For $r>e$ with $r\ge3$, $p^{-rD}N_r(T)\le C_p\,s_p(T)$, where
  $s_p(T)$ is the number of subgroups of $\mathbb Z_p^n/T\mathbb Z_p^n\cong\bigoplus_j\mathbb Z/p^{e_j}$. Hence
  $\alpha_p(T)\le C_p\,s_p(T)$.
- **(d) Subgroup count.** $s_p(T)\le(1+e)^n\,p^{\Phi_n}$, where
  - $\Phi_2=e_1=o_p(g_1(T))$;
  - $\Phi_3=e_1+e_2=o_p(g_2(T))$;
  - $\Phi_4=2e_1+e_2+e_3=o_p(g_1(T))+o_p(g_3(T))$.

### 2.1 Two crude counts over $\mathbb F_p$ ($p$ odd)

**(A0)** Let $q$ be a nondegenerate quadratic form on $\mathbb F_p^l$ ($l\ge1$) and $c\in\mathbb F_p$. Then
$\#\{q=c\}\le2p^{l-1}$.
- Proof: diagonalize, $q=\sum d_ix_i^2$ with $d_1\ne0$. For each $(x_2,\dots,x_l)$ there are at most $2$ values of
  $x_1$. ∎

**(A0′)** If $N$ is a nondegenerate quadratic space of dimension $j\ge0$ over $\mathbb F_p$, then
$|O(N)|\le2^jp^{j(j-1)/2}$.
- Proof: fix an orthogonal basis $f_1,\dots,f_j$ with $q(f_i)=d_i\ne0$; an isometry $g$ is determined by
  $(gf_1,\dots,gf_j)$.
- Suppose $gf_1,\dots,gf_{i-1}$ are chosen. They span a nondegenerate $(i-1)$-space $W$, and $gf_i$ must lie in
  $W^\perp$ (nondegenerate of dimension $j-i+1$) with $q(gf_i)=d_i$.
- By (A0) there are at most $2p^{j-i}$ choices, and the product over $i$ is $2^jp^{j(j-1)/2}$. ∎

**(A0″)** Let $f$ be a polynomial of degree $\le2$ on $\mathbb F_p^l$ whose quadratic part $Q$ is nonzero. Then $f$ has
at most $2p^{l-1}$ zeros.
- Proof: since $p$ is odd and $Q\ne0$, some $v$ has $Q(v)\ne0$; take $v$ as the first basis vector.
- Then $f=Q(v)s_1^2+s_1\ell(s')+h(s')$, which for each $s'=(s_2,\dots,s_l)$ has at most $2$ roots $s_1$. ∎

### 2.2 Proof of (a)

**Odd $p$: Hensel step.**
- Let $r\ge1$ and let $Y_0$ be primitive with $Y_0^TY_0\equiv S\pmod{p^r}$. The lifts modulo $p^{r+1}$ are
  $Y=Y_0+p^rH$, $H\in M_{m\times n}(\mathbb F_p)$.
- Since $2r\ge r+1$, $Y^TY\equiv Y_0^TY_0+p^r(H^TY_0+Y_0^TH)\pmod{p^{r+1}}$. So the lift is a solution iff
  $\phi(H)=c$ for a fixed $c\in\mathrm{Sym}_n(\mathbb F_p)$, where $\phi(H)=H^T\bar Y+\bar Y^TH$ and $\bar Y=Y_0\bmod p$.
- $\phi$ is onto $\mathrm{Sym}_n(\mathbb F_p)$:
  - $\bar Y$ has rank $n$, so there is $Z$ with $Z^T\bar Y=I_n$;
  - then $\phi(ZK)=K^T+K$ for every $K\in M_n(\mathbb F_p)$;
  - every symmetric matrix is $K+K^T$ with $K=S/2$.
- Hence exactly $p^{mn-n(n+1)/2}=p^D$ lifts are solutions, and they are primitive. This gives
  $P_{r+1}(S)=p^DP_r(S)$ and $P_r(S)=p^{(r-1)D}P_1(S)$.

**Odd $p$, $m=n+1$: bound for $P_1$.**
- A primitive $\bar Y$ with $\bar Y^T\bar Y=\bar S$ is an isometric isomorphism from $(\mathbb F_p^n,\bar S)$ onto
  the hyperplane $U=\mathrm{im}\,\bar Y$ of $(\mathbb F_p^m,\text{dot product})$. For a fixed $U$ the set of such maps
  is empty or an $O(\bar S)$-torsor. Hence $P_1(S)=|O(\bar S)|\cdot\#\{U: (U,\cdot)\cong(\mathbb F_p^n,\bar S)\}$.
- Write $U=w^\perp$ ($w\ne0$). Then $\mathrm{rad}(U)=U\cap U^\perp=w^\perp\cap\mathbb F_pw$, which is $\mathbb F_pw$ if
  $w\cdot w=0$ and $0$ otherwise. So $k:=\dim\mathrm{rad}(\bar S)\le1$; if $k\ge2$ then $P_1=0$.
- **Case $k=0$.** By (A0′), $|O(\bar S)|\le2^np^{n(n-1)/2}$, and there are at most $(p^m-1)/(p-1)\le2p^{m-1}=2p^n$
  hyperplanes. So $P_1\le2^{n+1}p^{n(n+1)/2}=2^{n+1}p^D$, using $D=n(n+1)/2$ when $m=n+1$.
- **Case $k=1$.**
  - Write $\bar S\cong N\perp R$ with $R$ the $1$-dimensional radical and $N$ nondegenerate of dimension $n-1$.
  - Every isometry has the form $\nu+r\mapsto\sigma\nu+\tau\nu+cr$, with $\sigma\in O(N)$, $\tau\in\mathrm{Hom}(N,R)$,
    $c\in\mathbb F_p^\times$. Conversely every such map is an isometry, since $R$ is the radical. So
    $|O(\bar S)|=(p-1)p^{n-1}|O(N)|\le(p-1)p^{n-1}2^{n-1}p^{(n-1)(n-2)/2}$.
  - $w$ must be isotropic. By (A0) there are at most $2p^{m-1}/(p-1)$ isotropic lines.
  - Multiplying, $P_1\le2^np^{\,n-1+(n-1)(n-2)/2+m-1}=2^np^D$. (Check: the exponent is $3+3+4=10$ for $(5,4)$ and
    $2+1+3=6$ for $(4,3)$.)
- Hence $P_r(S)\le2^{n+1}p^{rD}$ for all $r\ge1$.

**Odd $p$, $(m,n)=(5,2)$.**
- By (A0) there are at most $2p^4$ vectors $y_1$ with $y_1\cdot y_1=\bar s_{11}$.
- Given $y_1\ne0$, $y_2$ ranges over the affine hyperplane $\{y_1\cdot y_2=\bar s_{12}\}\cong\mathbb F_p^4$, on which
  $y_2\cdot y_2-\bar s_{22}$ is a polynomial whose quadratic part is the dot product restricted to $y_1^\perp$. That
  restriction has radical of dimension $\le1$, so it is nonzero.
- By (A0″) there are at most $2p^3$ choices of $y_2$. So $P_1\le4p^7=4p^D$, and $P_r\le4p^{rD}$.

**$p=2$.**
- For $r\ge1$ set
$$M_r(S)=\#\{Y\in M_{m\times n}(\mathbb Z/2^r)\ \text{primitive}:\ (Y^TY)_{ij}\equiv S_{ij}\ (2^r)\ (i\ne j),\ (Y^TY)_{ii}\equiv S_{ii}\ (2^{r+1})\}.$$
  This is well defined: if $\tilde y_i$ is replaced by $\tilde y_i+2^rh$, then
  $|\tilde y_i+2^rh|^2=|\tilde y_i|^2+2^{r+1}\tilde y_i\cdot h+2^{2r}|h|^2\equiv|\tilde y_i|^2\pmod{2^{r+1}}$.
- **Step 1: $P_{r+1}=2^{D+n}M_r$ for $r\ge1$.**
  - Reduction modulo $2^r$ maps the solutions counted by $P_{r+1}$ into those counted by $M_r$, because the diagonal
    of $Y^TY$ modulo $2^{r+1}$ depends only on $Y\bmod2^r$.
  - Conversely, a lift $Y=\tilde Y+2^rH$ ($H\in M_{m\times n}(\mathbb F_2)$) of an element counted by $M_r$
    automatically satisfies the diagonal conditions modulo $2^{r+1}$. Its off-diagonal conditions are
    $h_i\cdot\bar y_j+\bar y_i\cdot h_j=c_{ij}$ for $i<j$.
  - With $H=ZK$ and $Z^T\bar Y=I$, the linear part becomes $K\mapsto(K_{ij}+K_{ji})_{i<j}$, which is onto
    $\mathbb F_2^{n(n-1)/2}$.
  - So exactly $2^{mn-n(n-1)/2}=2^{D+n}$ lifts work.
- **Step 2: $M_{r+1}=2^DM_r$ for $r\ge2$.**
  - Lift as above. Since $2r\ge r+2$, the diagonal of the lift modulo $2^{r+2}$ is
    $|\tilde y_i|^2+2^{r+1}\tilde y_i\cdot h_i$, giving the conditions $\bar y_i\cdot h_i=c_{ii}$.
  - The off-diagonal conditions modulo $2^{r+1}$ are as before.
  - With $H=ZK$ the linear part is $K\mapsto((K_{ij}+K_{ji})_{i<j},(K_{ii})_i)$, which is onto
    $\mathbb F_2^{n(n+1)/2}$. So exactly $2^D$ lifts work.
- **Conclusion.** For $r\ge3$: $P_r=2^{D+n}M_{r-1}=2^{D+n}2^{(r-3)D}M_2\le2^{D+n+(r-3)D+2mn}=2^{rD}\,2^{n+2mn-2D}$. ∎

### 2.3 Proof of (b)

- If $p\nmid2\det T$, every solution modulo $p$ has rank $n$, so $N_r=P_r=p^{(r-1)D}P_1$ and $\alpha_p=P_1/p^D$ exactly.
- Diagonalize $\bar T=\mathrm{diag}(d_1,\dots,d_n)$ (all $d_i\ne0$). Then $P_1$ counts orthogonal tuples
  $(x_1,\dots,x_n)$ in $\mathbb F_p^m$ with $x_i\cdot x_i=d_i$.
- Choose them successively. At step $i$, $x_i$ runs over the solutions of $q=d_i$ in the nondegenerate space
  $W_{i-1}=\langle x_1,\dots,x_{i-1}\rangle^\perp$, of dimension $m-i+1$ and discriminant $\equiv d_1\cdots d_{i-1}$
  modulo squares.
- With [LN], writing $\epsilon=\eta(d_1)$ and $\epsilon'=\eta(-d_1d_2d_3)$:
  - $(5,4)$: $(p^4+p^2\epsilon)(p^3-p\epsilon)(p^2+p\epsilon')(p-\epsilon')=p^4(p^4-1)(p^2-1)$, so
    $\alpha_p=(1-p^{-2})(1-p^{-4})$.
  - $(5,2)$: the first two factors give $p^3(p^4-1)$, so $\alpha_p=1-p^{-4}$.
  - $(4,3)$: $(p^3-p)(p^2+p\epsilon'')(p-\epsilon'')=p^2(p^2-1)^2$ with $\epsilon''=\eta(-d_1d_2)$, so
    $\alpha_p=(1-p^{-2})^2$. ∎

### 2.4 Proof of (c): reduction to primitive solutions

**Setup.**
- Let $\mu$ be Haar measure on $M_{m\times n}(\mathbb Z_p)\cong\mathbb Z_p^{mn}$ with total mass $1$, and let
  $E_r(T)=\{X:X^TX\equiv T\ (p^r)\}$. This set is a union of $N_r(T)$ cosets of $p^rM_{m\times n}(\mathbb Z_p)$, so
  $p^{-rD}N_r(T)=p^{rn(n+1)/2}\mu(E_r(T))$.
- Let $r>e$. If $X\in E_r(T)$, then $\det(X^TX)\equiv\det T\pmod{p^r}$ and $o_p(\det T)=e<r$. So
  $o_p(\det X^TX)=e$, and in particular $X$ has rank $n$.

**Three standard facts.**
- **(F1) Hermite normal form.** Let $\mathcal H$ be the set of upper triangular $G$ with diagonal
  $(p^{l_1},\dots,p^{l_n})$ ($l_k\ge0$) and $G_{ik}\in\{0,\dots,p^{l_k}-1\}$ for $i<k$. Every
  $G'\in M_n(\mathbb Z_p)\cap GL_n(\mathbb Q_p)$ is $UG$ for a unique $U\in GL_n(\mathbb Z_p)$ and $G\in\mathcal H$.
- **(F2)** For $G\in M_n(\mathbb Z_p)\cap GL_n(\mathbb Q_p)$, the map $Y\mapsto YG$ on $M_{m\times n}(\mathbb Z_p)$ is
  linear of determinant $\det(G)^m$, so it multiplies $\mu$ by $|\det G|_p^m$.
- **(F3)** The map $\varphi_G:S\mapsto G^TSG$ on $\mathrm{Sym}_n(\mathbb Q_p)$ has determinant $\det(G)^{n+1}$.
  - Proof: the determinant is multiplicative in $G$; it equals $\prod_{i\le j}g_ig_j=\prod g_i^{n+1}$ for diagonal $G$
    and $1$ for elementary unipotent $G$ (then $\varphi_G$ is unipotent).
  - Hence $L_G:=\varphi_G^{-1}(\mathrm{Sym}_n(\mathbb Z_p))=G^{-T}\mathrm{Sym}_n(\mathbb Z_p)G^{-1}$ contains
    $\mathrm{Sym}_n(\mathbb Z_p)$ with index $[\mathrm{Sym}_n(\mathbb Z_p):\varphi_G(\mathrm{Sym}_n(\mathbb Z_p))]=|\det G|_p^{-(n+1)}$.

**Decomposition.** Every $X\in M_{m\times n}(\mathbb Z_p)$ of rank $n$ is uniquely $X=YG$ with $Y$ primitive and
$G\in\mathcal H$.
- Existence: let $\Lambda_X=(X\mathbb Q_p^n)\cap\mathbb Z_p^m$. It is a saturated rank-$n$ sublattice, so it has a basis
  forming a primitive $Y_0$, and $X=Y_0G'$ with $G'$ integral and invertible. By (F1), $G'=UG$; take $Y=Y_0U$.
- Uniqueness: if $X=YG=Y'G'$ with $Y,Y'$ primitive, then $Y\mathbb Z_p^n$ and $Y'\mathbb Z_p^n$ are saturated and have
  the same $\mathbb Q_p$-span as $X$, so both equal $\Lambda_X$. Then $Y'=YU$ with $U\in GL_n(\mathbb Z_p)$ and
  $G=UG'$, so $U=I$ by uniqueness in (F1).

**Counting.**
- Therefore
$$\mu(E_r(T))=\sum_{G\in\mathcal H}|\det G|_p^m\,\mu(F_G),\qquad F_G=\{Y\ \text{primitive}:\ G^T(Y^TY)G\equiv T\ (p^r)\}.$$
- The condition says that $Y^TY$ lies in the coset $T_G+p^rL_G$, where $T_G=G^{-T}TG^{-1}$.
  - Since $p^rL_G\supset p^r\mathrm{Sym}_n(\mathbb Z_p)$ with index $|\det G|_p^{-(n+1)}=p^{(n+1)o(G)}$ (by (F3); write
    $o(G)=o_p(\det G)$), the set $(T_G+p^rL_G)\cap\mathrm{Sym}_n(\mathbb Z_p)$ is a union of at most $p^{(n+1)o(G)}$
    classes $T'\bmod p^r$.
  - By (a), each class contributes $\mu\{Y\text{ prim}:Y^TY\equiv T'\}=p^{-rmn}P_r(T')\le C_pp^{rD-rmn}$.
- Call $G$ *admissible* if that set is nonempty, i.e. if $G^TSG\equiv T\ (p^r)$ for some $S\in\mathrm{Sym}_n(\mathbb Z_p)$.
  Then
$$p^{-rD}N_r(T)\le C_p\sum_{G\ \text{admissible}}p^{(n+1-m)\,o(G)}\le C_p\,\#\{G\ \text{admissible}\},\quad\text{since }m\ge n+1.$$
- **Admissible $G$ satisfy $TG^{-1}\in M_n(\mathbb Z_p)$.**
  - From $\det(G)^2\det S\equiv\det T\ (p^r)$ and $e<r$ we get $2o(G)\le e$.
  - Then $TG^{-1}=G^TS-p^rEG^{-1}$, where $G^TSG=T+p^rE$, and
    $p^rG^{-1}=p^r\operatorname{adj}(G)/\det G$ is integral because $r>e/2$.
- **Bijection with subgroups.**
  - $G\mapsto\Lambda_G:=G^{-1}\mathbb Z_p^n$ is a bijection from $\mathcal H$ onto the lattices containing
    $\mathbb Z_p^n$. This follows from (F1), since $\Lambda_{UG}=\Lambda_G$ and $\Lambda_G=\Lambda_{G'}$ forces
    $G'G^{-1}\in GL_n(\mathbb Z_p)$.
  - $TG^{-1}$ is integral iff $T\Lambda_G\subseteq\mathbb Z_p^n$ iff $\Lambda_G\subseteq T^{-1}\mathbb Z_p^n$.
  - So the set $\mathcal G'(T)=\{G\in\mathcal H:TG^{-1}\ \text{integral}\}$ is in bijection with the subgroups of
    $T^{-1}\mathbb Z_p^n/\mathbb Z_p^n\cong\mathbb Z_p^n/T\mathbb Z_p^n\cong\bigoplus_j\mathbb Z/p^{e_j}$ (Smith form).
- Hence $p^{-rD}N_r(T)\le C_ps_p(T)$ for all $r>e$ with $r\ge3$, and $\alpha_p(T)\le C_ps_p(T)$. ∎

### 2.5 Proof of (d): counting subgroups of $\bigoplus_j\mathbb Z/p^{e_j}$

**Reduction to a diagonal matrix.**
- Let $\Delta=\mathrm{diag}(p^{e_1},\dots,p^{e_n})$, with $e_j$ ascending.
- By the bijection of §2.4 applied to $\Delta$, $s_p(T)=\#\mathcal G'(\Delta)=\#\{G\in\mathcal H:\Delta G^{-1}\ \text{integral}\}$.
- Let $h_k$ be the $k$-th column of the upper triangular matrix $G^{-1}$. From $G^{-1}G=I$:
$$h_k=p^{-l_k}\Big(\varepsilon_k-\sum_{i<k}G_{ik}h_i\Big).$$
- So the condition is $\Delta h_k\in\mathbb Z_p^n$ for every $k$. The $k$-th diagonal entry gives
  $p^{e_k-l_k}\in\mathbb Z_p$, i.e. $l_k\le e_k$. Hence there are at most $\prod(1+e_k)\le(1+e)^n$ choices of
  $(l_1,\dots,l_n)$.

**Stage $k$.**
- Suppose $l_k$ and the columns $1,\dots,k-1$ of $G$ (which determine $h_1,\dots,h_{k-1}$) are fixed and admissible.
  The unknown $g=(G_{1k},\dots,G_{k-1,k})\in(\mathbb Z/p^{l_k})^{k-1}$ must satisfy
$$W_kg\equiv p^{e_k}\varepsilon_k\pmod{p^{l_k}},\qquad W_k=[\Delta h_1|\cdots|\Delta h_{k-1}]\in M_{n\times(k-1)}(\mathbb Z_p).$$
- $W_k$ has full column rank. If its elementary divisors are $p^{w_1}\mid\dots\mid p^{w_{k-1}}$, the solution set is
  empty or a coset of a kernel of size $\prod_ip^{\min(w_i,l_k)}$ (Smith form). This is at most
  $p^{(k-1-j)l_k+w_1+\dots+w_j}$ for every $0\le j\le k-1$.
- Moreover $w_1+\dots+w_j=o_p(g_j(W_k))$ is at most the valuation of the leading $j\times j$ minor:
  - $W_k[\{1..j\},\{1..j\}]=\Delta[\{1..j\},\{1..j\}]\,(G^{-1})[\{1..j\},\{1..j\}]$, since $\Delta$ is diagonal;
  - its determinant is $p^{E_j}p^{-L_j}$, where $L_j=l_1+\dots+l_j$.
- So the number of admissible $g$ at stage $k$ is at most $p^{\beta_k}$, with
$$\beta_k\le\min_{0\le j\le k-1}\big[(k-1-j)\,l_k+E_j-L_j\big].$$
  (This is [BD15] Prop. 4.6's $\beta_k$ applied to $\Delta$; for a diagonal matrix it is basis-independent.)

**Choices of $j$.**
- $n=4$: take $j=0,1,3$ for $k=2,3,4$. This gives $\beta_2+\beta_3+\beta_4\le l_2+(l_3+E_1-L_1)+(E_3-L_3)=E_1+E_3-2l_1\le2e_1+e_2+e_3$.
- $n=3$: $\beta_2+\beta_3\le l_2+E_2-L_2\le e_1+e_2$.
- $n=2$: $\beta_2\le E_1-L_1\le e_1$.

Summing over the at most $(1+e)^n$ tuples $(l_k)$ proves (d). (The exponents are sharp; for example $(\mathbb Z/p)^4$
has $\asymp p^4$ subgroups of order $p^2$.) ∎

### 2.6 Corollary 2.6 (global representation bounds)  [PROVED from Theorem S + Lemma 2]

Let $T$ be positive definite. Then:
- (i) for $T\in\mathrm{Sym}_4(\mathbb Z)$, $A(I_5,T)\le C_\varepsilon\det(T)^\varepsilon g_1(T)g_3(T)$;
- (ii) for $T\in\mathrm{Sym}_2(\mathbb Z)$, $A(I_5,T)\le C_\varepsilon\det(T)^{1+\varepsilon}g_1(T)$;
- (iii) for $T\in\mathrm{Sym}_3(\mathbb Z)$, $A(I_4,T)\le C_\varepsilon\det(T)^{\varepsilon}g_2(T)$.

*Proof.*
- By Theorem S, $A\le C\det(T)^{(m-n-1)/2}\prod_p\alpha_p$.
- Primes $p\nmid2\det T$ contribute at most $1$, by Lemma 2(b).
- For $p\mid2\det T$, Lemma 2(c,d) gives $\alpha_p\le C_p(1+e_p)^np^{\Phi_n(p)}$ (when $p=2\nmid\det T$, $e_2=0$ and
  $\alpha_2\le C_2$).
- Multiply, using $\prod_{p\mid\det T}(1+e_p)=d(\det T)$, $\prod_pp^{\Phi_n(p)}=g_1g_3$, $g_1$ or $g_2$ respectively,
  and $\prod_{p\mid2\det T}C_p\le2^{24}\cdot(2^{24})^{\omega(\det T)}\le2^{24}d(\det T)^{24}$. Then
$$A(I_m,T)\le C'\det(T)^{\frac{m-n-1}2}\,d(\det T)^{n+24}\,\Pi_n(T),\qquad \Pi_4=g_1g_3,\ \Pi_2=g_1,\ \Pi_3=g_2,$$
  and (i)–(iii) follow from [Div]. ∎

### 2.7 Remarks

- **Relation to [BD20] Cor. 1.4.** (iii) is [BD20] Cor. 1.4, now proved at every prime. The same argument with
  $(m,n)=(3,2)$ gives [BD20] Cor. 1.3: the hyperplane count of §2.2 works for every $m=n+1$, and the $p=2$ device
  for every $m\ge n$.
- **Relation to [BD15] Prop. 4.10.** (i) implies [BD15] Prop. 4.10, since for every $i,j,A,B$ we have
  $o_p(g_1)\le o_p(\Lambda_{ij})$ and $o_p(g_3)\le o_p(\mu_{A,B})$. Unlike Prop. 4.10, (i) is invariant under
  $T\mapsto U^TTU$ with $U\in GL_4(\mathbb Z)$. §8.4 uses exactly that.
- **Why no assumption on $T$ is needed.** In (c) the weight $p^{(n+1-m)o(G)}$ is at most $1$, so no structural
  assumption on $T$ enters. The good-prime factors in (b) are $<1$, so the product over good primes is at most $1$
  without any appeal to $L$-functions.

----------------------------------------------------------------------------------------------------------------------

## 3. Gram reduction  [PROVED]

**Lemma 3.1 (coincidences).** For $k\ge1$ let $T_k$ be the number of $k$-tuples of **pairwise distinct** points of $F$
with pairwise distances $<\rho$. Then
$$N_5(\lambda)=T_4+6T_3+7T_2+T_1,\qquad T_1=|F|.$$
- Proof: classify $4$-tuples by the set partition $\pi$ of $\{1,2,3,4\}$ given by $x^i=x^j$. Listing the distinct
  points in order of first occurrence is a bijection onto the $|\pi|$-tuples counted by $T_{|\pi|}$, since all
  pairwise-distance conditions are inherited.
- The numbers of partitions with $4,3,2,1$ blocks are the Stirling numbers $1,6,7,1$. ∎

**Lemma 3.2 (distinct points in a cap).** Let $x\ne y\in F$ with $|x-y|<\rho$. Then:
- $|x-y|^2=2\lambda-2x\cdot y$ is even and positive, so $2\le|x-y|^2<\rho^2$;
- $x,y$ are linearly independent: $y=\pm x$ would force $y=x$ or $|x-y|=2\sqrt\lambda\ge\rho$. ∎

**Lemma 3.3 (parametrization).** Let $(x^1,\dots,x^k)$, $2\le k\le4$, be pairwise distinct points of $F$ with pairwise
distances $<\rho$. Put $y^i=x^i-x^1$, $a_i=|y^i|^2/2$, $G_{ij}=y^i\cdot y^j$ ($2\le i,j\le k$). Then:
- $a_i\in\mathbb Z$ and $1\le a_i<L$;
- $x^1\cdot y^i=x^1\cdot x^i-\lambda=-a_i$;
- $G_{ii}=2a_i$ and $|G_{ij}|\le|y^i||y^j|<\rho^2=2L$.

So the Gram matrix of $(x^1,y^2,\dots,y^k)$ is $\begin{pmatrix}\lambda&-a^T\\-a&G\end{pmatrix}$. Furthermore:
- the map $(x^1,\dots,x^k)\mapsto X=[x^1|y^2|\cdots|y^k]\in M_{5\times k}(\mathbb Z)$ is injective;
- $\mathrm{rank}\,X$ equals the rank of the tuple;
- the Gram matrix is positive definite iff the rank is $k$.

Consequently, if $T_k^{(k)}$ denotes the rank-$k$ part of $T_k$, then:
- $T_4^{(4)}\le\sum_{T\in\mathcal T(\lambda,L)}A(I_5,T)$;
- the Gram matrix $M$ of a rank-3 triple lies in $\mathcal M(\lambda,L)$;
- the Gram matrix of a pair is $M_2(a)=\begin{pmatrix}\lambda&-a\\-a&2a\end{pmatrix}$ with $1\le a<L$. ∎

**Counts and sizes (used only for orientation and Hadamard bounds).**
- $\#\mathcal T(\lambda,L)\le L^3(4L+1)^3\le125L^6<2\rho^{12}$, $\#\mathcal M\le L^2(4L+1)$ and $\#\mathcal B\le L(4L+1)^2$.
- For $M\in\mathcal M$, rows $2$ and $3$ have squared norm $a^2+4a^2+c^2<9L^2$, and $|u|^2<9L^2$ for $u\in\mathcal B$.
- Hadamard: $\det M\le\lambda\cdot2a\cdot2b<4\lambda L^2=\lambda\rho^4$ and $\det T\le\lambda(2L)^3=\lambda\rho^6$.
- So all determinants are $\le\lambda^2$, and $d(\det)\lesssim_\varepsilon\lambda^\varepsilon$.

(Remark: the trivial count $\#\mathcal T\asymp\rho^{12}$ shows that the target $\lambda^{3/2}=\rho^{12}$ amounts to
"$A(I_5,T)\lesssim\lambda^\varepsilon$ on average over $\mathcal T$". Corollary 2.6 is not $O(\lambda^\varepsilon)$
pointwise, and §4–§7 control the average of $g_1g_3$.)

----------------------------------------------------------------------------------------------------------------------

## 4. The core lemma  [PROVED from CITED Ba]

For $M\in\mathrm{Sym}_d(\mathbb Z)$ with $\Delta:=\det M>0$ and $u\in\mathbb Z^d$, let
$\mathrm{ind}(M,u)=[\mathbb Z^d:M\mathbb Z^d+\mathbb Z u]$.

**Lemma 4.1.**
- (i) $\mathrm{ind}(M,u)=\gcd(\Delta,\operatorname{adj}(M)u)$, which is the gcd of the $d\times d$ minors of the
  $d\times(d+1)$ matrix $[M|u]$.
- (ii) $\mathrm{ind}(M,u)=\Delta/\mathrm{ord}(u)$, where $\mathrm{ord}(u)$ is the order of $u$ in
  $D_M=\mathbb Z^d/M\mathbb Z^d$.
- (iii) $\mathrm{ind}(M,u)=\#\{\xi\in M^{-1}\mathbb Z^d/\mathbb Z^d:\xi\cdot u\in\mathbb Z\}$.

*Proof.*
- (i) The index of a full-rank lattice generated by the columns of an integer $d\times(d+1)$ matrix is the gcd of its
  maximal minors. These minors are $\Delta$ and, by Cramer's rule, $\pm(\operatorname{adj}(M)u)_j$.
- (ii) $[\mathbb Z^d:M\mathbb Z^d+\mathbb Zu]=[\mathbb Z^d:M\mathbb Z^d]/[M\mathbb Z^d+\mathbb Zu:M\mathbb Z^d]$.
- (iii) $(u,\xi)\mapsto\xi\cdot u\bmod1$ is a perfect pairing $D_M\times(M^{-T}\mathbb Z^d/\mathbb Z^d)\to\mathbb Q/\mathbb Z$, and
  $M^{-T}=M^{-1}$. The annihilator of $\langle u\rangle$ has order $\Delta/\mathrm{ord}(u)$. ∎

**Lemma 4.2 (geometry of numbers).** Let $\Gamma\subset\mathbb R^d$ be a lattice with $\lambda_1(\Gamma^*)\ge\tau>0$.
Then $\#(\Gamma\cap\bar B(0,R))\le V_d\,(R+\tfrac{d^2}{2\tau})^d/\operatorname{covol}(\Gamma)$.
- By [Ba], $\lambda_d(\Gamma)\le d/\tau$.
- With independent $v_i\in\Gamma$, $|v_i|=\lambda_i$, rounding the coordinates of any $x=\sum c_iv_i$ shows that the
  covering radius is $\mu\le\frac12\sum_i\lambda_i\le\frac d2\lambda_d\le\frac{d^2}{2\tau}$.
- The Voronoi cells of the points of $\Gamma\cap\bar B(0,R)$ are disjoint up to null sets, have volume
  $\operatorname{covol}(\Gamma)$, and lie in $B(0,R+\mu)$. ∎

**Theorem 4.4 (Core Lemma).** Let $d\in\{2,3\}$, let $M\in\mathrm{Sym}_d(\mathbb Z)$ with $\Delta=\det M>0$, and let
$R>0$. Assume rows $2,\dots,d$ of $M$ have Euclidean norm $\le R$, and let $B\subset\mathbb Z^d\cap\bar B(0,R)$. Then
$$\sum_{u\in B,\ (M^{-1}u)_1\ne0}\mathrm{ind}(M,u)\ \le\ C_d\,R^d\,g_{d-1}(M)\,d(s_d),\qquad C_d=V_d(1+d^2/2)^d,$$
where $s_1\mid\dots\mid s_d$ are the invariant factors of $D_M$ ($s_1\cdots s_k=g_k(M)$). So $C_2=9\pi$ and
$C_3=\frac{4\pi}3(5.5)^3<697$.

*Proof.*
- Let $B'=\{u\in B:(M^{-1}u)_1\ne0\}$. By Lemma 4.1(iii), the sum equals $\sum_\xi\#(\Gamma_\xi\cap B')$ over
  $\xi\in M^{-1}\mathbb Z^d/\mathbb Z^d$, where $\Gamma_\xi=\{u\in\mathbb Z^d:\xi\cdot u\in\mathbb Z\}$.
- $\Gamma_\xi$ has index $\mathrm{ord}(\xi)$: the image of $u\mapsto\xi\cdot u$ in $\mathbb Q/\mathbb Z$ has order
  exactly $\mathrm{ord}(\xi)$, since $q\xi\cdot\mathbb Z^d\subset\mathbb Z$ forces $q\xi\in\mathbb Z^d$.
- Its dual is $\Gamma_\xi^*=\mathbb Z^d+\mathbb Z\xi\subset M^{-1}\mathbb Z^d$. Put $\tau=1/R$.
- **(i) Short vectors are on one line.** If $\eta=M^{-1}v\in M^{-1}\mathbb Z^d$ with $|\eta|<\tau$, then for $i\ge2$,
  $|v_i|=|\mathrm{row}_i(M)\cdot\eta|<R\tau=1$, so $v_i=0$ and $\eta\in\mathbb Z\,M^{-1}e_1$.
- **(ii) Case $\lambda_1(\Gamma_\xi^*)\ge\tau$.** By Lemma 4.2,
  $\#(\Gamma_\xi\cap B')\le V_d(R+d^2R/2)^d/\mathrm{ord}(\xi)=C_dR^d/\mathrm{ord}(\xi)$.
- **(iii) Case $\lambda_1(\Gamma_\xi^*)<\tau$.**
  - Take $0\ne\eta\in\Gamma_\xi^*$ with $|\eta|<\tau$. By (i), $\eta=v_1M^{-1}e_1$ with $v_1\ne0$.
  - For $u\in\Gamma_\xi\cap B$: $\eta\cdot u\in\mathbb Z$ and $|\eta\cdot u|<\tau R=1$, so $\eta\cdot u=0$.
  - Hence $(M^{-1}u)_1=(M^{-1}e_1)\cdot u=0$, using that $M^{-1}$ is symmetric. So $\Gamma_\xi\cap B'=\emptyset$.
- **(iv) The sum over $\xi$.** $D_M^*\cong\bigoplus\mathbb Z/s_i$, so
$$\sum_\xi\frac1{\mathrm{ord}(\xi)}\le\sum_{q\mid s_d}\frac{\#\{\xi:q\xi=0\}}q=\sum_{q\mid s_d}\frac{\prod_i\gcd(q,s_i)}q\le s_1\cdots s_{d-1}\,d(s_d)=g_{d-1}(M)\,d(s_d).$$
- Combining (ii)–(iv) gives the claim. ∎

**Remark (the special hyperplane cannot be dropped).** On $\{(M^{-1}u)_1=0\}$, $\mathrm{ind}(M,u)$ is typically of
size $\approx\Delta/g$, which is huge. Numerically the on-plane sum exceeds the off-plane sum by factors from about
$80$ to $7.6\cdot10^4$ (§12). This is why flags must be switched (§5).

----------------------------------------------------------------------------------------------------------------------

## 5. Flag switching  [PROVED]

For $T\in\mathcal T(\lambda,L)$ and each of $A=\{1,2,3\},\{1,2,4\},\{1,3,4\}$ (with $k$ the missing index), put:
- $M_A=T[A,A]$;
- $u_A=T[A,k]\in\mathbb Z^3$;
- $g^{(A)}(T)=$ the gcd of the $3\times3$ minors of the $3\times4$ block $T[A,:]$, which equals $\mathrm{ind}(M_A,u_A)$
  by Lemma 4.1(i).

Then:
- $M_A\in\mathcal M(\lambda,L)$, as a principal submatrix of a positive definite matrix of the right shape;
- $u_A=(-a_k,G_{ik},G_{jk})\in\mathcal B(L)$ for $A=\{1,i,j\}$;
- the map $T\mapsto(M_A,u_A)$ is injective, because $T_{kk}=-2(u_A)_1$;
- $g_1(T)\mid g_1(M_A)$ and $g_3(T)\mid g^{(A)}(T)$.

**Lemma 5.1.** For every $T\in\mathcal T(\lambda,L)$ there is $A$ with $(M_A^{-1}u_A)_1\ne0$.

*Proof.*
- By Cramer's rule, $\det M_A\cdot(M_A^{-1}u_A)_1=\det[u_A|M_A^{(2)}|M_A^{(3)}]=\pm\mu_{A,\{2,3,4\}}(T)$, the minor of
  $T$ with rows $A$ and columns $\{2,3,4\}$.
- The cofactor $C_{k1}(T)=(-1)^{k+1}\det T[\{1..4\}\setminus\{k\},\{2,3,4\}]=\pm\mu_{A,\{2,3,4\}}(T)$, and
  $C_{k1}(T)=\operatorname{adj}(T)_{1k}=\det(T)\,(T^{-1})_{1k}$.
- If all three vanish, then $T^{-1}e_1\in\mathbb Re_1$, so $Te_1\in\mathbb Re_1$, i.e. $T_{k1}=-a_k=0$ for
  $k=2,3,4$. This contradicts $a_k\ge1$ (Lemma 3.3). ∎

(The special plane of $A=\{1,i,j\}$ is exactly where the projection of $y^k$ to $\mathrm{span}(x^1,y^i,y^j)$ lies in
$\mathrm{span}(y^i,y^j)$.)

----------------------------------------------------------------------------------------------------------------------

## 6. Step D: divisor sums over $\mathcal M(\lambda,L)$  [PROVED]

**Proposition 6.1 (unweighted).** For all integers $\lambda\ge1$ and reals $L>0$ with $L\le\lambda$,
$$\sum_{M\in\mathcal M(\lambda,L)}g_2(M)\ \le\ 90\pi\,L^3\,d(\lambda)\max_{1\le a<L}d(a(2\lambda-a))\ \lesssim_\varepsilon\ \lambda^{\varepsilon}L^3.$$

*Proof.*
- **Special lines.** Write $M=M(a,b,c)$, $M_2=M_2(a)=\begin{pmatrix}\lambda&-a\\-a&2a\end{pmatrix}$ (so
  $\det M_2=a(2\lambda-a)>0$), and $u'=(-b,c)$.
  - The $2\times2$ minors of rows $\{1,2\}$ of $M$ are those of $[M_2|u']$. So
    $g_2(M)\mid g^{(12)}:=\mathrm{ind}(M_2,u')$.
  - $\operatorname{adj}(M_2)=\begin{pmatrix}2a&a\\a&\lambda\end{pmatrix}$, hence $(\operatorname{adj}(M_2)u')_1=a(c-2b)$,
    and the special line of flag $\{1,2\}$ is $c=2b$.
  - By the symmetry $b\leftrightarrow a$ (swapping indices $2,3$), $g_2(M)\mid g^{(13)}$, with special line $c=2a$.
  - Both lines at once give $a=b=c/2$, hence $4ab-c^2=0$. This contradicts positive definiteness of the lower right
    $2\times2$ block.
- **Summing.** Hence $\sum g_2\le\sum_{c\ne2b}g^{(12)}+\sum_{c\ne2a}g^{(13)}$, and the two sums are equal by symmetry.
- **Applying the 2D core lemma.** Theorem 4.4 with $d=2$ applies to $M_2$ (row $2$ has norm $\sqrt5a<\sqrt5L$) and
  $B'=\{(-b,c):1\le b<L,|c|<2L\}\subset\bar B(0,\sqrt5L)$, with $R=\sqrt5L$. It gives
  $\sum_{(b,c)\in B',c\ne2b}g^{(12)}\le9\pi\cdot5L^2\cdot\gcd(\lambda,a)\,d(a(2\lambda-a))$, since
  $g_1(M_2)=\gcd(\lambda,a)$.
- **Sum over $a$.** Finally $\sum_{1\le a<L}\gcd(\lambda,a)\le\sum_{t\mid\lambda}t\cdot\#\{a<L:t\mid a\}\le L\,d(\lambda)$. ∎

**Proposition 6.2 (weighted).** Under the same hypotheses,
$\sum_{M\in\mathcal M(\lambda,L)}g_1(M)g_2(M)\lesssim_\varepsilon\lambda^{O(\varepsilon)}L^3$.

*Proof.*
- Write $g_1=\sum_{t\mid g_1}\varphi(t)$. If $t\mid g_1(M)=\gcd(\lambda,a,b,c)$, then $M=tM_0$ with
  $M_0\in\mathcal M(\lambda/t,L/t)$ (same shape) and $g_2(M)=t^2g_2(M_0)$. The map $M\mapsto M_0$ is injective.
- By Proposition 6.1 for $(\lambda/t,L/t)$:
  $\sum_{t\mid g_1(M)}g_2(M)\le t^2\cdot90\pi(L/t)^3d(\lambda)\max d\lesssim\lambda^{O(\varepsilon)}L^3/t$. (The family
  is empty if $L/t\le1$, and $a/t<L/t\le\lambda/t$.)
- Hence $\sum g_1g_2\lesssim\lambda^{O(\varepsilon)}L^3\sum_{t\mid\lambda}\varphi(t)/t\le\lambda^{O(\varepsilon)}L^3d(\lambda)$. ∎

----------------------------------------------------------------------------------------------------------------------

## 7. Nondegenerate $4$-tuples  [PROVED]

**Proposition 7.1.** $T_4^{(4)}\lesssim_\varepsilon\lambda^{O(\varepsilon)}L^6=\lambda^{3/2+O(\varepsilon)}$.

*Proof.*
- **Local bound.** By Lemma 3.3 and Corollary 2.6(i), with $\det T\le\lambda^2$:
$$T_4^{(4)}\le\sum_{T\in\mathcal T}A(I_5,T)\le C_\varepsilon\lambda^{2\varepsilon}\sum_{T\in\mathcal T}g_1(T)g_3(T).$$
- **Flag switching.** By Lemma 5.1, each $T$ is off the special plane of some $A$, and $g_1g_3\le g_1(M_A)g^{(A)}(T)$
  for every $A$. So
$$\sum_{T}g_1g_3\le\sum_{A}\ \sum_{T:\,(M_A^{-1}u_A)_1\ne0}g_1(M_A)\,\mathrm{ind}(M_A,u_A)\le3\sum_{M\in\mathcal M}g_1(M)\sum_{u\in\mathcal B,\ (M^{-1}u)_1\ne0}\mathrm{ind}(M,u),$$
  using the injectivity of $T\mapsto(M_A,u_A)$ and the symmetry of the box under permutations of $\{2,3,4\}$.
- **Core lemma.** Theorem 4.4 with $d=3$ and $R=3L$ (§3: rows $2,3$ of $M$ and all $u\in\mathcal B$ have norm $<3L$)
  bounds the inner sum by $697\cdot27L^3g_2(M)d(\det M)$.
- **Step D.** Proposition 6.2 then gives $\sum_Tg_1g_3\lesssim\lambda^{O(\varepsilon)}L^3\cdot L^3$. ∎

----------------------------------------------------------------------------------------------------------------------

## 8. Degenerate configurations  [PROVED]

### 8.1 Singles

$T_1=|F|\le(2\sqrt\lambda+1)^3\max_{0\le N\le\lambda}r_2(N)\lesssim_\varepsilon\lambda^{3/2+\varepsilon}$.
- Fix the first three coordinates. Then $r_2(0)=1$, and $r_2(N)\le4d(N)$ for $N\ge1$ (the Gaussian-integer case of
  the argument in Lemma 8.3). ∎

### 8.2 Pairs (Siegel with $(m,n)=(5,2)$)

$T_2=\sum_{1\le a<L}A(I_5,M_2(a))$ (Lemma 3.3), with $\det M_2(a)=a(2\lambda-a)\le2L\lambda$ and
$g_1(M_2(a))=\gcd(\lambda,a)$. By Corollary 2.6(ii),
$$T_2\le C_\varepsilon(2L\lambda)^{1+\varepsilon}\sum_{a<L}\gcd(\lambda,a)\le C_\varepsilon(2L\lambda)^{1+\varepsilon}L\,d(\lambda)\lesssim_\varepsilon\lambda^{O(\varepsilon)}\lambda L^2=\lambda^{3/2+O(\varepsilon)}.\ ∎$$

### 8.3 Circle lemma

**Lemma 8.3.** Let $N\ge2$, $\lambda\ge1$, and let $P\subset\mathbb R^N$ be an affine $2$-plane. Then the circle
$C=P\cap\{|z|^2=\lambda\}$ contains at most $\max\{2,\ 6\max_{1\le M\le3072\lambda^6}d(M)\}\lesssim_\varepsilon\lambda^\varepsilon$ points
of $\mathbb Z^N$.

*Proof.*
- **Setting up the binary form.**
  - Suppose $C$ contains lattice points $p_1,p_2,p_3$. They are not collinear, so $W=P-p_1$ is a rational $2$-plane.
    Let $\Lambda=\mathbb Z^N\cap W$, a rank-$2$ lattice with $\lambda_2(\Lambda)\le2\sqrt\lambda$ (it contains
    $p_2-p_1$ and $p_3-p_1$).
  - Take a Lagrange-reduced basis $v_1,v_2$ ($|v_1|\le|v_2|\le2\sqrt\lambda$). The lattice points of $C$ are $p_1+w$
    with $w=sv_1+tv_2$ and $|w|^2+2p_1\cdot w=0$.
  - In coordinates $w=(s,t)\in\mathbb Z^2$ this reads $w^T\mathsf Bw+2\delta^Tw=0$, with
    $\mathsf B=\mathrm{Gram}(v_1,v_2)=\begin{pmatrix}\alpha&\beta\\\beta&\gamma\end{pmatrix}$ integral positive
    definite, $\delta=(p_1\cdot v_1,p_1\cdot v_2)\in\mathbb Z^2$, $\Delta=\det\mathsf B\ge1$.
- **Completing the square.**
  - Put $z=\Delta w+\operatorname{adj}(\mathsf B)\delta\in\mathbb Z^2$. The map $w\mapsto z$ is injective.
  - Using $\mathsf B\operatorname{adj}\mathsf B=\Delta I$, one gets $z^T\mathsf Bz=\Delta^2(w^T\mathsf Bw+2\delta^Tw)+\Delta\delta^T\operatorname{adj}(\mathsf B)\delta=N_0:=\Delta\,\delta^T\operatorname{adj}(\mathsf B)\delta$.
  - If $N_0=0$, then $\delta=0$ and $z=0$, so there is only one point, a contradiction. Hence $N_0\ge1$.
- **Reduction to a norm equation.**
  - $\alpha z^T\mathsf Bz=(\alpha z_1+\beta z_2)^2+\Delta z_2^2$, so the points inject into the solutions of
    $X^2+\Delta Y^2=\alpha N_0$.
  - $X+Y\sqrt{-\Delta}\in\mathcal O_K$, $K=\mathbb Q(\sqrt{-\Delta})$, has norm $\alpha N_0$.
  - By [NT], the number of ideals of norm $M$ is multiplicative and at most $k+1$ on $p^k$, hence at most $d(M)$. Each
    principal ideal has at most $6$ generators. So there are at most $6d(\alpha N_0)$ solutions.
- **Size.** $\alpha,\gamma\le4\lambda$, $|\beta|\le2\lambda$, $\Delta\le16\lambda^2$, $|\delta_i|\le2\lambda$. Hence
  $\delta^T\operatorname{adj}(\mathsf B)\delta\le48\lambda^3$ and $\alpha N_0\le4\lambda\cdot16\lambda^2\cdot48\lambda^3=3072\lambda^6$. ∎

### 8.4 Rank-3 triples: the complement trick

**Lemma 8.4 (covolume duality).** For a rational subspace $V\subset\mathbb R^N$,
$\operatorname{covol}(\mathbb Z^N\cap V^\perp)=\operatorname{covol}(\mathbb Z^N\cap V)$.

*Proof.*
- **A basis of the complement.**
  - $\mathbb Z^N\cap V$ is saturated; extend a basis $b_1,\dots,b_d$ of it to a basis $b_1,\dots,b_N$ of $\mathbb Z^N$.
  - Let $b_i^*$ be the dual basis, the columns of $B^{-T}$; they are integral.
  - Then $b_{d+1}^*,\dots,b_N^*$ lie in $V^\perp$ and form a basis of $\mathbb Z^N\cap V^\perp$: if
    $z\in\mathbb Z^N\cap V^\perp$, then $z=\sum_j(z\cdot b_j)b_j^*$ with $z\cdot b_j=0$ for $j\le d$.
- **Comparing covolumes.**
  - The Gram matrix of $(b_j^*)$ is $H^{-1}$, where $H=B^TB$ and $\det H=1$.
  - By the Schur complement, with $H=\begin{pmatrix}H_{11}&H_{12}\\H_{21}&H_{22}\end{pmatrix}$ split as $d+(N-d)$:
    $(H^{-1})_{22}=(H_{22}-H_{21}H_{11}^{-1}H_{12})^{-1}$ and $\det H=\det H_{11}\det(H_{22}-H_{21}H_{11}^{-1}H_{12})$.
  - Hence $\det(H^{-1})_{22}=\det H_{11}=\operatorname{covol}(\mathbb Z^N\cap V)^2$. ∎

**Lemma 8.5.** Let $M\in\mathrm{Sym}_3(\mathbb Z)$ be nonsingular and $k\ge1$. Then:
- $g_1(M\oplus(k))=\gcd(g_1(M),k)$;
- $g_3(M\oplus(k))=\gcd(\det M,k\,g_2(M))=g_2(M)\gcd(Q,k)$, where $Q=\det M/g_2(M)\in\mathbb Z$.

*Proof.* A $3\times3$ minor of $M\oplus(k)$ with rows $R$ and columns $C$ is one of the following:
- $\det M$, if $4\notin R\cup C$;
- $k$ times a $2\times2$ minor of $M$, if $4\in R\cap C$;
- $0$, if $4$ is in exactly one of $R$, $C$ (a zero row or column).

Also $g_2(M)\mid\det M$ by Laplace expansion. ∎

**Proposition 8.6.** $T_3^{(3)}\lesssim_\varepsilon\lambda^{O(\varepsilon)}\sqrt\lambda\,\rho^2L^3=\lambda^{3/2+O(\varepsilon)}$.

*Proof.*
- **The complement vector.** For a rank-3 distinct triple, let $V=\mathrm{span}(x^1,x^2,x^3)$ and
  $\Lambda^\perp=\mathbb Z^5\cap V^\perp$, a rank-$2$ lattice. Let $w$ be its shortest vector, with ties broken by a
  fixed rule. Map the triple to $X=[x^1|y^2|y^3|w]\in M_{5\times4}(\mathbb Z)$.
  - The map is injective, and $X^TX=M\oplus(k)$ with $M\in\mathcal M(\lambda,L)$ (Lemma 3.3) and $k=|w|^2\ge1$.
  - By Lagrange reduction, $\operatorname{covol}^2=|v_1|^2|v_2|^2-(v_1\cdot v_2)^2\ge\frac34|v_1|^4$, so
    $k\le\frac2{\sqrt3}\operatorname{covol}(\Lambda^\perp)$.
  - By Lemma 8.4, $\operatorname{covol}(\Lambda^\perp)=\operatorname{covol}(\mathbb Z^5\cap V)\le\operatorname{covol}(\mathbb Zx^1+\mathbb Zy^2+\mathbb Zy^3)=\sqrt{\det M}$.
- **Local bound.** By Corollary 2.6(i) and Lemma 8.5, with $K(M)=\frac2{\sqrt3}\sqrt{\det M}\le\frac2{\sqrt3}\sqrt\lambda\rho^2$
  and $\det(M\oplus k)\le2\lambda^3$:
$$T_3^{(3)}\le\sum_{M\in\mathcal M}\sum_{k\le K(M)}A(I_5,M\oplus(k))\le C_\varepsilon\lambda^{3\varepsilon}\sum_{M}g_2(M)\sum_{k\le K(M)}\gcd(g_1,k)\gcd(Q,k).$$
- **Sum over $k$.** Use $\gcd(A,k)\le\sum_{s\mid A,s\mid k}s$. Then
  $\sum_{k\le K}\gcd(g_1,k)\gcd(Q,k)\le\sum_{s\mid g_1,t\mid Q}st\frac K{\mathrm{lcm}(s,t)}=K\sum_{s,t}\gcd(s,t)\le K\sigma(g_1)d(Q)\le Kg_1d(g_1)d(Q)$.
- **Conclusion.** Therefore
  $T_3^{(3)}\lesssim\lambda^{O(\varepsilon)}\sqrt\lambda\rho^2\sum_{\mathcal M}g_1g_2\lesssim\lambda^{O(\varepsilon)}\sqrt\lambda\,\rho^2L^3$
  (Proposition 6.2). And $\sqrt\lambda\,\rho^2L^3=\lambda^{1/2+1/4+3/4}/8$. ∎

**Remark ([FAILED] fixed-flag version).** For $T=M\oplus(k)$ and the flag $A=\{1,2,3\}$, the block $T[A,:]=[M|0]$ has
$g^{(A)}=\det M$. So the flag form of [BD15] Prop. 4.10 (STATUS §6 Step A) only gives $A\lesssim g_1(M)\det M$. In
the numerics of §12, $\det M/g_3$ has median about $176$. That loses a factor $\approx\det M/(g_2\gcd(Q,k))$, which is
far too much. The invariant form Cor. 2.6(i) is essential here.

### 8.5 Rank-2 triples and rank-2 $4$-tuples

- In a rank-2 tuple of distinct points, $x^1,x^2$ are independent (Lemma 3.2), so every other point lies on the great
  circle $\mathrm{span}(x^1,x^2)\cap\{|z|^2=\lambda\}$.
- By Lemma 8.3: $T_3^{(2)}\le T_2\cdot C_\varepsilon\lambda^\varepsilon$ and $T_4^{(2)}\le T_2\cdot(C_\varepsilon\lambda^\varepsilon)^2$. ∎

### 8.6 Rank-3 $4$-tuples (Jarník-type argument)

**Proposition 8.7.** $T_4^{(3)}\le324\,T_3^{(3)}\max\{3,C_\varepsilon\lambda^\varepsilon\}$.

*Proof.*
- **Setup.**
  - Four vectors spanning a $3$-space contain a basis. Choose the first such triple $(x^i,x^j,x^k)$, $i<j<k$; it is
    counted by $T_3^{(3)}$, with $4$ choices of positions.
  - The fourth point $x^l$ lies in $\Lambda_V\cap S_V$ with $|x^l-x^i|<\rho$, where $V$ is the span of the triple,
    $\Lambda_V=\mathbb Z^5\cap V$, and $S_V=V\cap\{|z|^2=\lambda\}$, a $2$-sphere of radius $R=\sqrt\lambda$.
- **Covering by sub-caps.**
  - Let $\{c_i\}$ be a maximal $(\rho/4)$-separated subset of $\{z\in S_V:|z-x^i|<\rho\}$. The caps of chordal radius
    $\rho/4$ around the $c_i$ cover that set.
  - The caps of radius $\rho/8$ around the $c_i$ are disjoint and lie in the cap of radius $9\rho/8$ around $x^i$.
  - By Archimedes (area $\le\pi s^2$, with equality for $s\le2R$), there are at most $81$ of them.
- **Coplanarity in a sub-cap.** Any four lattice points in one sub-cap are coplanar.
  - The sub-cap lies in the solid cylinder $\{|z-(z\cdot\hat c)\hat c|\le r_0,\ R-h\le z\cdot\hat c\le R\}$, with
    $r_0=\rho/4$ and $h=r_0^2/(2R)$. This uses $R-z\cdot\hat c=|z-c|^2/(2R)$ and $|z-(z\cdot\hat c)\hat c|\le|z-c|$.
  - A tetrahedron with vertices in this convex set has volume $\le\pi r_0^2h=\pi\rho^4/(512R)=\pi/512<1/6$.
  - A lattice tetrahedron in $\Lambda_V$ has volume $\ge\operatorname{covol}(\Lambda_V)/6\ge1/6$, since
    $\operatorname{covol}^2$ is a positive integer.
- **Conclusion.** So the lattice points in one sub-cap are coplanar. They lie on a circle (plane $\cap\,S_V$), or there
  are at most $2$ of them. Lemma 8.3 bounds each sub-cap by $\max\{3,C_\varepsilon\lambda^\varepsilon\}$, and
  $4\cdot81=324$. ∎

----------------------------------------------------------------------------------------------------------------------

## 9. Final summation (Theorem A)  [PROVED]

With $L=\lambda^{1/4}/2$ and $\rho^2=\lambda^{1/4}$, every quantity below is $\lesssim_\varepsilon\lambda^{3/2+O(\varepsilon)}$:

| quantity | bound | explicit size | source |
|---|---|---|---|
| $T_1=\#F$ | $(2\sqrt\lambda+1)^3\cdot4\max d$ | $\lambda^{3/2+\varepsilon}$ | §8.1 |
| $T_2$ | $C_\varepsilon(2L\lambda)^{1+\varepsilon}L\,d(\lambda)$ | $\lambda\cdot L^2=\lambda^{3/2}/4$ | §8.2, Cor 2.6(ii) |
| $T_3^{(2)}$ | $T_2\cdot C_\varepsilon\lambda^\varepsilon$ | $\lambda^{3/2+O(\varepsilon)}$ | §8.5 |
| $T_3^{(3)}$ | $\lambda^{O(\varepsilon)}\sqrt\lambda\,\rho^2L^3$ | $\lambda^{1/2}\lambda^{1/4}\lambda^{3/4}/8$ | §8.4 |
| $T_4^{(2)}$ | $T_2\cdot C_\varepsilon^2\lambda^{2\varepsilon}$ | $\lambda^{3/2+O(\varepsilon)}$ | §8.5 |
| $T_4^{(3)}$ | $324\,T_3^{(3)}\,C_\varepsilon\lambda^\varepsilon$ | $\lambda^{3/2+O(\varepsilon)}$ | §8.6 |
| $T_4^{(4)}$ | $\lambda^{O(\varepsilon)}L^3\cdot L^3$ | $\lambda^{3/2}/64$ | §7 |

By Lemma 3.1, $N_5(\lambda)=T_4^{(4)}+T_4^{(3)}+T_4^{(2)}+6(T_3^{(3)}+T_3^{(2)})+7T_2+T_1\lesssim_\varepsilon\lambda^{3/2+O(\varepsilon)}$.
Renaming $\varepsilon$ proves Theorem A. ∎

Exponent bookkeeping in $\rho$: the nondegenerate count is $\rho^{12}$. It comes from
$(\#\text{ of }u\in\mathcal B)\times(\#\text{ of }M\in\mathcal M)\approx\rho^6\times\rho^6$. The local factor $g_1g_3$
is absorbed by the core lemma (a factor $g_2(M)$ per $M$) and by Step D (the average of $g_1g_2$ over $\mathcal M$ is
$\lambda^{O(\varepsilon)}$). There is no loss anywhere except $\lambda^{O(\varepsilon)}$.

----------------------------------------------------------------------------------------------------------------------

## 10. The short proof for $n=4$ (Theorem B)  [PROVED]

Setting: $\rho=\lambda^{1/6}$, $L=\rho^2/2$, $F_4=\{x\in\mathbb Z^4:|x|^2=\lambda\}$, and
$N_4=\#\{(x^1,x^2,x^3)\in F_4^3:|x^i-x^j|<\rho\}=T_3+3T_2+T_1$ (Stirling numbers $1,3,1$).

- **$T_1$.** $T_1=r_4(\lambda)\le(2\sqrt\lambda+1)^2\max r_2\lesssim\lambda^{1+\varepsilon}$.
- **Rank-3 triples.** These are counted by $\sum_{M\in\mathcal M(\lambda,L)}A(I_4,M)$.
  - By Cor. 2.6(iii) this is $\lesssim\lambda^{O(\varepsilon)}\sum_{\mathcal M}g_2(M)\lesssim\lambda^{O(\varepsilon)}L^3$
    (Proposition 6.1, which holds verbatim since it does not involve the ambient dimension).
  - $L^3=\rho^6/8=\lambda/8$.
- **Pairs (complement trick in $\mathbb Z^4$).**
  - For distinct $x^1,x^2$, let $V=\mathrm{span}(x^1,x^2)$. Then $\mathbb Z^4\cap V^\perp$ has rank $2$, and its
    shortest vector $w$ has $k=|w|^2\le\frac2{\sqrt3}\sqrt{\det M_2(a)}$ (Lemma 8.4).
  - $(x^1,x^2)\mapsto[x^1|y^2|w]$ is injective, with Gram matrix $M_2(a)\oplus(k)$.
  - As in Lemma 8.5, $g_2(M_2\oplus(k))=\gcd(\det M_2,k\,g_1(M_2))=g_1(M_2)\gcd(\det M_2/g_1(M_2),k)$.
  - By Cor. 2.6(iii), $T_2\lesssim\lambda^{O(\varepsilon)}\sum_{a<L}\gcd(\lambda,a)\sqrt{2a\lambda}\le\lambda^{O(\varepsilon)}\sqrt{2L\lambda}\,L\,d(\lambda)$.
    This is $\lambda^{1/2}\rho^3\lambda^{O(\varepsilon)}=\lambda^{1+O(\varepsilon)}$.
- **Rank-2 triples.** These are at most $T_2\cdot C_\varepsilon\lambda^\varepsilon$ (Lemma 8.3 in $\mathbb R^4$).

Hence $N_4(\lambda)\lesssim_\varepsilon\lambda^{1+\varepsilon}$. ∎

What this proof uses:
- only Siegel's formula with $m=n+1=4$, through Cor. 2.6(iii) (which is [BD20] Cor. 1.4, now proved at $p=2$);
- the $2$D core lemma;
- the two-line switch;
- no CRT counting.

It reproduces [BD20]'s theorem and its degenerate case (which [BD20] "leave[s] to the reader", l.428).

----------------------------------------------------------------------------------------------------------------------

## 11. Remarks

- **Where $n=5$ was critical.**
  - The structure $\Phi_4=o_p(g_1)+o_p(g_3)$ in Lemma 2(d) matches the core lemma, which absorbs exactly one $g_3$ into
    a $g_2(M)$, and Step D, which absorbs $g_1g_2$.
  - For $n=6$ (that is, $m=6$ and $5$-tuples) the analogous exponent would be $\Phi_5=2e_1+2e_2+e_3+e_4=o_p(g_2)+o_p(g_4)$.
    The scheme would then need a $4$-dimensional core lemma weighted by $g_2$ and a Step D for $4\times4$ blocks.
  - Not attempted. This is not a claim.
- **Uniformity.** All constants depend only on $\varepsilon$. The only $\lambda$-dependence enters through divisor
  functions of integers $\le3072\lambda^6$ and through $\omega(\det T)$.
- **The remaining exposure** is to the CITED theorems: Siegel in the critical case $m=n+1$; Banaszczyk, for which any
  constant suffices; [LN]; and [NT]. None of them is used outside its stated hypotheses.

----------------------------------------------------------------------------------------------------------------------

## 12. Numerical evidence  [NUMERICAL]

All scripts and outputs are in `targets/siegel-caps/code/constructor/`. All arithmetic is exact integer arithmetic
(Python with numpy int64 or Fractions). These checks are not part of the proof.

- **`subgroups_check.py`** (Lemma 2(c)/(d)), output in `subgroups_check.out`.
  - The HNF/stage count $\#\mathcal G'(\Delta)$ equals the brute-force number of subgroups of
    $\bigoplus\mathbb Z/p^{e_j}$ for every type of order $\le64$ ($p=2,3$, $n\le4$).
  - $s\le(1+e)^np^{\Phi_n}$ holds for all $75$ types tested. The maximum of $s/p^{\Phi_n}$ is $12.75$, at type $(2,2,3)$ and $p=2$.
- **`local_density_check.py`** (Lemma 2(a),(c)), output in `local_density_check.out`.
  - The $p=2$ identities $P_{r+1}=2^{D+n}M_r$ ($r=1,2,3$) and $M_{r+1}=2^DM_r$ ($r=2,3$) hold **exactly** for every
    residue class, with $(m,n)=(3,2)$.
  - The inequality $p^{-rD}N_r(T)\le C_ps_p(T)$ holds for **every** $T\bmod p^r$ with $o_p(\det T)<r$, in seven cases
    $(m,n,p,r)$ including $(4,3,2,3)$, $(4,3,3,2)$, $(5,2,2,4)$, $(5,2,3,3)$; about $7\cdot10^5$ matrices in all.
  - Worst ratio $p^{-rD}N_r/s_p$: $3.0$ at $p=2$ (against $C_2\ge256$), and $\le0.99$ at odd $p$ (against
    $C_p\in\{4,8,16\}$).
- **`core_lemma_check.py`** (Theorem 4.4), outputs in `core_lemma_check.out` and `core_lemma_exhaustive.out`.
  - Random and exhaustive matrices $M\in\mathcal M(\lambda,L)$, for $\lambda$ prime, highly composite, and prime
    powers, with $L\le40$.
  - Worst ratio (off-plane sum)/(bound): $5.8\cdot10^{-4}$ for $d=3$ and $1.5\cdot10^{-2}$ for $d=2$.
  - The normalized sum $S_{\rm off}/(|\mathcal B|\,g_2\,d(\det M))$ stays $\le0.73$ (random) and $\le0.62$
    (exhaustive), consistent with the lemma being sharp up to constants.
  - On-plane sums are about $80$ to $7.6\cdot10^4$ times the off-plane sums.
- **`siegel_bound_check.py`** (Cor. 2.6), output in `siegel_bound_check.out`.
  - Exact $A(I_5,T)$ for $1137$ matrices $T\in\mathrm{Sym}_4$ ($570$ represented). The families are random Gram
    matrices, $tT_0$ for $t\le7$, $YG$, and $M\oplus(k)$.
  - $A/(g_1g_3)$ does not grow with $g_1g_3$: its maximum over the family $7T_0$, where $g_1g_3\le9604$, is $38.4$.
  - The overall maximum is $69120$, which reflects $|O_5(\mathbb Z)|=3840$.
  - For $A(I_4,T)$ ($659$ matrices $T\in\mathrm{Sym}_3$), $\max A/g_2=2304$.

----------------------------------------------------------------------------------------------------------------------

## 13. Return to coordinator

- **Is $n=5$ proved?** Yes, unconditionally (Theorem A, §9), modulo the CITED classical results of §1.2 and §1.5, and
  pending hostile audit and blind reconstruction.
  - There is no conditional step and no isolated missing lemma.
  - The two weak points of STATUS §6 are removed:
    - the $p=2$ case of the Bourgain–Demeter local densities (GAP in the published proofs) is reproved here for all
      $p$;
    - the conditionally convergent $m=n+2$ Siegel case is avoided by the complement trick.
- **The five steps to check first** are listed in §0.2:
  1. Lemma 2(c,d): the reduction to subgroup counts and the invariant exponent $o_p(g_1)+o_p(g_3)$.
  2. Lemma 2(a,b) at $p=2$ and at good primes, and the hypotheses of Theorem S for $(5,4)$ and $(5,2)$.
  3. Core Lemma 4.4.
  4. Flag switching (Lemma 5.1) and Step D (§6).
  5. The degenerate cases: the complement trick (§8.4), the circle lemma, the Jarník step, and pairs via $(5,2)$.
- **Byproduct.** The published $n=4$ theorem of [BD20], and the local inputs of [BD15] Thm 4.1(b), rely on a $p=2$
  argument that does not work as written. The statements are true; Lemma 2 repairs them.

## References

- [Ba] W. Banaszczyk, New bounds in some transference theorems in the geometry of numbers, Math. Ann. 296 (1993) 625–635.
- [BD15] J. Bourgain, C. Demeter, New bounds for the discrete Fourier restriction to the sphere in 4D and 5D, IMRN 2015,
  no. 11, 3150–3184; arXiv:1310.5244.
- [BD20] J. Bourgain, C. Demeter, Three applications of the Siegel mass formula, GAFA Seminar 2017–2019, LNM 2256 (2020)
  99–111; arXiv:1811.12828.
- [BRS] J. Bourgain, Z. Rudnick, P. Sarnak, Spatial statistics for lattice points on the sphere I: individual results,
  Bull. Iranian Math. Soc. 43 (2017) 361–386.
- [Ki] Y. Kitaoka, Arithmetic of Quadratic Forms, Cambridge Tracts in Math. 106, CUP 1993 (§5.6 local densities, §6.8
  Siegel's theorem).
- [LN] R. Lidl, H. Niederreiter, Finite Fields, Encyclopedia Math. Appl. 20, Thms 6.26–6.27.
- [Si35] C. L. Siegel, Über die analytische Theorie der quadratischen Formen, Ann. of Math. 36 (1935) 527–606.
- [Si] C. L. Siegel, Lectures on the analytical theory of quadratic forms, IAS 1934–35, revised 1949.
- [HW] G. H. Hardy, E. M. Wright, An Introduction to the Theory of Numbers, Thm 315.
- [Ne] J. Neukirch, Algebraic Number Theory, Ch. I §8.
