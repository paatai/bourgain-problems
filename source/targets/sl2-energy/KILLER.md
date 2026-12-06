# sl2-energy: KILLER report (first pass)

Role: KILLER (PROTOCOL.md, prompts/ROLES.md). Read: `NOTE.md`; `STATUS.md` Sections 4-8 (Section 9 for comparison);
BK arXiv:1310.7190v3 Section 6 (`/agent/work/arxiv/txt/1310.7190v3.txt`, l.1925-2510); Oh arXiv:1602.05861v2
(Theorem 1.1, Assumption (A), Section 2). Not read: CONSTRUCTOR*, ALT* (first pass).

All numbers below come from exact integer computations, tagged NUMERICAL (evidence, not proof). The code in
`code/killer/` is independent of `code/` and shares nothing with it. Floating point is used only to place points
in KAK bins: it decides which pairs get tested, never the result of a test. Reproduction commands are in
Section 6, and the logs are in `code/killer/runs/`.

## 0. Verdicts

| claim | verdict |
|---|---|
| **C1** $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$ (STATUS 6) | **SURVIVES** |
| F1: BK Lemma (6.23) for every fixed $\kappa\in(0,1)$, in particular up to $1/3$ | SURVIVES |
| F2: kept points in a slab are collinear and $N^{1-\kappa}$-separated | SURVIVES. The proof gives $\|A-B\|\ge N^{1-\kappa_1}$ exactly and needs only $A\in\mathcal S'$ |
| F3: $E(P)\ll N^{2+\varepsilon}\sum_\alpha E(P\cap\mathcal S_{N,\alpha})$ for every $P$ in a dyadic shell | SURVIVES |
| F4: $\max_{M\ne0}r(M)\ll N^{1+\varepsilon}$ | SURVIVES. The maximum is $r(\pm2I)=\frac6\pi N\log N+O(N)$, so "$\ll N$" would be false |
| F5, the layers, the deep-part bound $(\#X)^2(1+\max r)$ | SURVIVES |
| **C2** cocompact analogue $N^4\ll E(\Gamma\cap B_N)\ll N^{4+\varepsilon}$ (STATUS 7) | **SURVIVES** |
| C2 extensions (commensurable groups, totally real fields) | SURVIVES, with one precision: the slab constant must shrink with $[F:\mathbb Q]$ |
| **C3** the classes $D\in\{0,4\}$ lie between $cN^3$ and $N^{3+\varepsilon}$ (STATUS 8.5) | **SURVIVES**. One side remark is off by a factor 2, and the quoted $D=4$ constant is pre-asymptotic |

Nothing is BROKEN and nothing is UNCLEAR. Section 4 lists corrections for STATUS; none of them affects a theorem.

## 1. C1

### 1.1 F1 (BK Lemma (6.23)) for $\kappa$ up to and beyond $1/3$

**Tried.** I read the proof (l.2240-2331) line by line, looking for any use of a small $\kappa$. The three cases give
$$\textstyle\sum_{K,M}KM\,N^{\varepsilon}(1+\frac NM),\qquad \sum_{K,M}\frac{N^{1-\kappa_1}}K\,N^{\varepsilon}M(1+\frac NM),\qquad
\sum_{K,M}\frac{N^{1-\kappa_1}}K\cdot K\cdot M\,N^{\varepsilon}(1+\frac NM),$$
each $\ll N^{2-\kappa_1+\varepsilon}$. They use only $K<N^{1-\kappa_1}$, $M\le N$ and the divisor bound, so every fixed
$\kappa_1\in(0,1)$ works. The column condition follows from $A\mapsto A^T$. Theorem 1.32's "sufficiently small
$\kappa$" (l.707) is never used. Typo: at l.2316, "$N^{1-\gk-1}/K$" should be $N^{1-\kappa_1}/K$.

**NUMERICAL** (`sweep_x.sh`; $X(\kappa)=\mathcal S_N\setminus\mathcal S'(\kappa)$ computed exactly by marking lines; Frobenius norm).
The table gives $\#X(\kappa)/\#\mathcal S_N$ and $c(\kappa)=\#X(\kappa)/(N^{2-\kappa}\log^2N)$.

| N | $\#\mathcal S_N$ | X(1/4) | X(1/3) | X(1/2) | X(2/3) | X(0.8) | c(2/3) | c(0.8) |
|---|---|---|---|---|---|---|---|---|
| 200 | 239,796 | 99.99% | 99.0% | 82.4% | 50.5% | 26.3% | 3.69 | 3.89 |
| 800 | 3,842,932 | 99.8% | 96.1% | 66.3% | 30.7% | 13.1% | 3.56 | 3.69 |
| 3200 | 61,454,436 | 99.1% | 90.8% | 50.1% | 17.4% | 6.3% | 3.48 | 3.70 |

So $\#X(\kappa)\approx(3.5\text{ to }3.9)\,N^{2-\kappa}\log^2N$, which is the shape of the proof (two dyadic sums). For the sup
norm, $c(0.8)=4.49$ at N = 3200. F1 holds.

**Caveat (not a break; it limits what numerics can test).** With this constant, $X(1/3)$ becomes a minority of
$\mathcal S_N$ only around $N\sim10^8$ (rough extrapolation from the $\kappa=2/3, 0.8$ constants). So at every
computable $N$ the "deep part" is essentially all of $\mathcal S_N$, and the layers are nearly empty: at N = 60 with
K = 4 (`layers`), $\#P_0=\#P_1=\#P_2=0$, $\#P_3=40$, and $\#X(1/3)=21276$ out of 21316. Moreover
$E(X(1/3))\ge(\#X(1/3))^2\approx12N^{10/3}\log^4N$, which exceeds $N^{11/3}$ for every $N$ below about $10^{24}$.
The missing lemma "$E(X(1/3))\ll N^{11/3-\eta}$" (STATUS 10) is therefore invisible to numerics, and numerics on
$X(\kappa)$ at accessible $N$ are really numerics on $\mathcal S_N$.

### 1.2 F2 (spacing; BK l.2333-2349)

**Tried.** I re-derived the argument with the corrected (6.21), $rv_1=(av_2-cv_1)(br-as)$, which `symcheck.py`
verifies symbolically. The printed version fails. Counterexample:
$A=\begin{pmatrix}-4&-3\\-1&-1\end{pmatrix}$, $M=(v_1,v_2)^T(r,s)=(-3,-1)^T(-3,0)$, so
$B=A+M=\begin{pmatrix}5&-3\\2&-1\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)$. Here $rv_1=9=(av_2-cv_1)(br-as)=1\cdot9$, but
the printed product is $(cv_1+av_2)(br-as)=7\cdot9=63$.

The factor $av_2-cv_1=k\cdot(a,c)$ with $k=(v_2,-v_1)$, $|k|=|v|$, is still admissible in (6.22). Put
$T=N^{1-\kappa_1}$ and suppose $\|M\|<T$. Then $|v|,|(r,s)|<T$. If $rv_1=0$, one factor vanishes, which (6.22) forbids.
Otherwise $\|M\|\ge|rv_1|>T^2/(|v||(r,s)|)=T^2/\|M\|$, a contradiction. Hence $\|A-B\|\ge T$, with no $\varepsilon$ and
no constant.

Only the entries of $A$ enter, so $A\in\mathcal S'(\kappa)$ suffices. Collinearity: if
$A^{-1}B=I+t_1v_1(Jv_1)^T$ and $A^{-1}C=I+t_2v_2(Jv_2)^T$, then $\mathrm{tr}(B^{-1}C)=2+t_1t_2\det[v_1,v_2]^2$. So
$\det(B-C)=0$ forces $v_1\parallel v_2$, i.e. one unipotent coset.

**NUMERICAL** (`slab`). Bins have size $(c/N,c/N,c)$ in $(\alpha,\beta,t)$ with $c=1/2$, and every ordered pair inside
the lem:slab window around each point is tested.

| | N=100 F | N=200 F | N=120 S |
|---|---|---|---|
| ordered pairs in the window | 137,280 | 659,776 | 506,880 |
| pairs with $\det(A-B)\ne0$ | 0 | 0 | 0 |
| max $\lvert\det(A-B)\rvert$ in the doubled window | 1 | 1 | 2 |
| min $\|A-B\|/N^{1-\kappa}$ over $A\in\mathcal S'(\kappa)$, any $B$ in the window; $\kappa=\frac13,\frac12,\frac23,0.8$ | 1.35, 1.14, 1.10, 1.26 | 1.09, 1.14, 1.04, 1.10 | 1.19, 1.19, 1.03, 1.21 |
| max $\#(\mathcal S'(\kappa)\cap\text{bin})$ against $N^\kappa$ | 1,1,3,3 vs 4.6,10,22,40 | 1,3,5,8 vs 5.8,14,34,69 | 2,2,4,9 vs 4.9,11,24,46 |
| max $\#(\mathcal S_N\cap\text{bin})$ | 16 | 39 | 40 |

The doubled window already contains $|\det|=1$, so lem:slab's window is essentially sharp.

### 1.3 F3 (energy decoupling for any subset of a dyadic shell)

**Tried.**
1. **Hypotheses of Oh's Theorem 1.1, read in the source.** $S=\{tx:x\in S_0,\ t\in[C_1,C_2]\}\subset\mathbb R^{n+1}$,
   where $S_0$ is a compact $C^4$ surface of dimension $n-1$ and non-vanishing Gaussian curvature (no sign
   condition), lying in an affine subspace that misses $0$. The conclusion is
   $\|f\|_p\lesssim_\varepsilon\delta^{n/p-(n-1)/2-\varepsilon}(\sum_a\|\Xi_a*f\|_p^p)^{1/p}$ for
   $p\ge2+4/(n-1)$, endpoint included. Here $n=3$ and $p=4$ is the endpoint. Sections of
   $x^2-y^2+z^2-w^2=0$ have curvature of signature $(1,1)$. With $\delta\asymp N^{-2}$ and caps of angular size
   $\delta^{1/2}\asymp1/N$, the constant is $N^{1/2+\varepsilon}$, i.e. $N^{2+\varepsilon}$ in energy form. OK.
2. **Transference (l.2460-2473).** For any finite $P$, the sum $f=\sum_{\xi\in P}e(x\cdot\xi)$ is periodic modulo
   the dual lattice. Hence $N^{-4}\|f\|_{L^4(B_N)}^4\asymp E(P)$, and likewise for each $f_\alpha$. Nothing about
   $\mathcal S_N'$ is used beyond $P\subset\tilde C_{1/N}\cap[\|\xi\|\asymp N]$. OK for every $P$ in a dyadic shell.
3. **Points a write-up must state** (none of them changes the bound):
   - Lemma 6.6 assumes $\|\xi\|\asymp N$, but BK apply it to all of $\mathcal S_N'$, so split into dyadic shells.
     For the shell at scale $N_i\le N$, use slabs of angular size $c/N_i$. F2 still gives at most
     $2N_i/N^{1-\kappa}+1\ll N^\kappa$ kept points per slab, so every bound is uniform in $i$, and F5 costs
     $(\log N)^3$.
   - A decoupling cap has full radial extent ($\Delta t<\log2$ in the shell $N/2\le\|g\|_F<N$), while lem:slab
     needs $|\Delta t|<c$. A cap is a union of $O(1)$ lemma slabs, and F5 absorbs this.
   - "1-periodic" (l.2470) is loose: the frequencies $((a+d)/2,\dots)$ are half-integral, and $f$ is periodic
     modulo the dual lattice. Harmless.
   - The whole ball has $O(N^2\log N)$ slabs, not $O(N^2)$. This is irrelevant after the shell split.

**NUMERICAL** (`dec`). The table gives $E(P)/\sum_\alpha E(P\cap\text{bin}_\alpha)$, divided by $N^2$, for
$P\subset\{N/2\le\|g\|_F<N\}$ ($c=1/2$).

| P | N=50 | N=100 |
|---|---|---|
| whole shell | 8.44 | 6.16 |
| shell ∩ S'(1/2) | 0.82 | 2.02 |
| shell ∩ S'(2/3) | 4.77 | 7.31 |
| shell ∩ S'(0.8) | 9.57 | 11.51 |
| shell ∩ X(1/2) | 7.38 | 4.35 |
| shell ∩ X(2/3) | 3.74 | 1.61 |
| shell ∩ X(0.8) | 1.37 | 0.56 |

Every ratio is $O(N^2)$. The $\mathcal S'$ ratios grow only because $\mathcal S'$ fills more of the shell: $\mathcal S'(1/2)$
is 5.8% of the shell at N = 50 and 13.7% at N = 100. When each bin holds at most one point, F3 reads
$E(P)\ll N^{2+\varepsilon}\#P$; for $\#P\asymp N^2$ this is the conjecture itself for such $P$, which is consistent
with how the layered argument uses it.

### 1.4 F4 ($\max_{M\neq0}r(M)\ll N^{1+\varepsilon}$)

**Tried.**
1. **Divisor lemma, re-derived** (identity and discriminant $p^2D(D-4)$ checked in `symcheck.py`). On $X_M$ we have
   $(pb-aq)(pc-as)=-(Da^2-pDa+p^2)$.
   - For $D=0$ the right side is $-p^2\ne0$ for every $a$.
   - For $D=4$ it is $-(2a-p)^2$, which vanishes only at $a=p/2$ (one line).
   - Every other $a$ gives at most $2d(|F(a)|)\ll N^\varepsilon$ pairs $(b,c)$, and then $d$ is fixed ($p\ne0$
     after multiplying by $J$).

   So $r(M)\ll N^{1+\varepsilon}$ for all $M\ne0$. OK.
2. **Search for large $r$.** I computed the exact maximum over all $M\ne0$ in $[-2N,2N]^4$ and searched the
   families $mI$, $mD_0$, $mE_{11}$, $2I+mE_{12}$, $m\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $mJ$, and small $M$
   (`energy`, `fam`).

| N (F) | 25 | 50 | 75 | 100 | 125 | 150 | 175 | 200 |
|---|---|---|---|---|---|---|---|---|
| $\max_{M\ne0}r$ (always at $M=\pm2I$) | 209 | 485 | 837 | 1137 | 1505 | 1869 | 2245 | 2593 |
| the same $/(N\log N)$ | 2.60 | 2.48 | 2.59 | 2.47 | 2.49 | 2.49 | 2.48 | 2.45 |
| max $r$ over $D\notin\{0,4\}$ (at $M=mD_0$, $m\in\{12,24,72,96\}$) | 160 | 392 | 648 | 856 | 1144 | 1472 | 1792 | 2216 |
| max $r$ over primitive generic $M$ with $\|M\|\ge N$ | 16 | 20 | 28 | 28 | 32 | 32 | 36 | 36 |

For the sup norm, $\max r=r(2I)=245,541,1213,1901,2685$ at N = 20, 40, 80, 120, 160.

The overall maximum is $r(\pm2I)=\#\{g\in\mathcal S_N:\mathrm{tr}\,g=2\}$. The unipotents are $I+tv(Jv)^T$ with
$\|\cdot\|_F^2=2+t^2|v|^4$, so
$r(2I)=1+\sum_{v\text{ prim}/\pm}2\lfloor\sqrt{N^2-2}/|v|^2\rfloor=\frac6\pi N\log N+O(N)$. Hence
$\max_{M\ne0}r\gg N\log N$: the bound $N^{1+\varepsilon}$ is right, and "$\ll N$" would be false. STATUS's "largest
$r$ = 7.7N" refers to $\|M\|\ge N$ only and is correct as stated. A matrix with $r(M)\gg N^{1+\varepsilon}$ cannot
exist (theorem), and none with $r/(N\log N)$ growing was seen.

### 1.5 F5, the layers, and the deep part

**Tried.**
- **Disjointness and covering.** $P_0=\mathcal S'(\kappa_1)$, $P_j=X(\kappa_j)\setminus X(\kappa_{j+1})$ and
  $X_K=X(1/3)$ are disjoint and cover the shell, because $X(\kappa)$ decreases in $\kappa$. This follows from the
  definitions and was also checked numerically (nesting test in `layers`).
- **Each layer uses its own $\kappa$.** $P_j\subset\mathcal S'(\kappa_{j+1})$, so F2 with $\kappa_{j+1}$ gives at
  most $2N^{\kappa_{j+1}}+1$ points per slab. Then
  $E(P_j)\ll N^{2+\varepsilon}N^{2\kappa_{j+1}}\#X(\kappa_j)\ll N^{4+\kappa_j+2\varepsilon_0+2\varepsilon}\le N^{13/3+\varepsilon_0+2\varepsilon}$
  for $j\le K-1$. For $j=0$, use $\#P_0\le\#\mathcal S_N$.
- **Deep part.** Since $r_X\le r_{\mathcal S_N}$, $r_X(0)=\#X$ (because $X=-X$) and $\sum r_X=(\#X)^2$:
  $E(X)=\sum_Mr_X(M)^2\le r_X(0)^2+\max_{M\ne0}r_X\cdot\sum_Mr_X\le(\#X)^2(1+\max_{M\neq0}r)$.
- **F5** is Hölder applied to $\|\sum_{i\le k}f_i\|_4$, which needs disjoint pieces; the pieces are disjoint.
- **Uniformity.** $K=1/(3\varepsilon_0)$ is fixed, so the constants in F1 are uniform.

STATUS step 3 is correct and even has a spare $2\varepsilon$. The linear choice $\kappa_j=j\varepsilon_0$ suffices,
since $2\kappa_{j+1}-\kappa_j=\kappa_j+2\varepsilon_0\le1/3+\varepsilon_0$.

## 2. C2 (cocompact analogue)

**Tried.**
1. **The algebra and the order.** $B=(-1,3)_{\mathbb Q}$ has Hilbert symbols $(-1,3)_2=(-1,3)_3=-1$ and
   $(-1,3)_\infty=+1$, so it is a division algebra of discriminant 6, split at $\infty$.
   $\mathcal O=\mathbb Z\langle1,i,j,ij\rangle$ is an order, and $\mathrm{nrd}=x_0^2+x_1^2-3x_2^2-3x_3^2\in\mathbb Z$.
   The embedding $i\mapsto J$, $j\mapsto\mathrm{diag}(\sqrt3,-\sqrt3)$ gives $\mathrm{nrd}=\det$ and
   $\|A\|_F^2=2(x_0^2+x_1^2+3x_2^2+3x_3^2)$ (`symcheck.py`, which also finds no nonzero solution of nrd = 0 in
   $[-30,30]^4$).
2. **At most one point per slab.** lem:slab is a statement in $\mathrm{SL}_2(\mathbb R)$. In a $(c/N,c,c/N)$ window,
   $|\det(A_1-A_2)|\le2(\cosh c-1)+c^2+3c^2/N^2$, which is about $0.505$ at $c=1/2$ (and at most $0.70$ for every
   $N\ge2$). For $A_i\in\mathcal O$, $\mathrm{nrd}(A_1-A_2)$ is an integer, so it is $0$. In a division algebra
   that forces $A_1=A_2$. Yes, at most one point per slab.
3. **Decoupling applies.** $P\subset\iota(\mathcal O)$, a lattice in $\mathbb R^4$, so $f$ is periodic modulo
   $\iota(\mathcal O)^*$, and the transference of 1.3(2) applies verbatim. Decoupling only sees the Fourier support,
   so the lattice does not matter. Hence $E(\Gamma\cap\text{shell})\ll N^{2+\varepsilon}\#(\Gamma\cap B_N)\ll N^{4+\varepsilon}$,
   and $E\ge(\#)^2\asymp N^4$. For cosets $g_i(\Gamma\cap\Gamma')\subset g_i\mathcal O$ (again a lattice) the same
   holds.
4. **Extensions.**
   - **Commensurable groups (and conjugates).** Use finitely many translates
     $g_i(\Gamma\cap\Gamma')\cap B_N\subset g_i(\Gamma\cap B_{CN})$; left multiplication is linear, and F5 combines
     the pieces. OK.
   - **Totally real $F$ with $[F:\mathbb Q]=n$.** The $n-1$ compact places give
     $|\sigma_i(\mathrm{nrd}(A_1-A_2))|=|\sigma_i(A_1)-\sigma_i(A_2)|^2\le4$, so
     $|N_{F/\mathbb Q}\,\mathrm{nrd}(A_1-A_2)|\le4^{n-1}(2(\cosh c-1)+c^2+o(1))$. STATUS's "$\ll c^2<1$" holds only
     with $c=c(n)\asymp2^{-n}$ (the precision noted in Section 0); with that choice the argument goes through.
     Decouple in the split coordinate for each frozen value of the others, then average using periodicity in
     $\mathbb R^{4n}$. OK.
   - **Arithmetic groups.** Non-cocompact arithmetic Fuchsian groups are commensurable, up to conjugation, with
     $\mathrm{SL}_2(\mathbb Z)$, so STATUS's "only case left" is right.

**NUMERICAL** (`kquat`; order $\mathbb Z\langle1,i,j,ij\rangle\subset(-1,3)_{\mathbb Q}$, Frobenius ball).

| N | $\#(\Gamma\cap B_N)$ | E | E/#² | $\max_{M\ne0}r$ | pairs in the $c=\frac12$ slab window | pairs in the doubled window |
|---|---|---|---|---|---|---|
| 50 | 2,740 | 60,804,948 | 8.099 | 232 (4.6N) | | |
| 100 | 9,972 | 855,381,396 | 8.602 | 504 (5.0N) | 0 | 0 |
| 200 | 40,100 | 14,054,173,380 | 8.740 | 1064 (5.3N) | 0 | 0 |
| 300 | 88,580 | 68,243,368,356 | 8.697 | 1608 (5.4N) | | |
| 400 | 161,508 | 230,009,249,028 | 8.818 | 2248 (5.6N) | 0 | 0 |

- Pairs first appear only in the 4× window (1736, 11112, 31784 at N = 100, 200, 400).
- The nrd = 4 class is exactly $\{M=2g\}$ with $r=1$ (its $\sum r^2$ equals $\#$), as it must be without unipotents.
- E/#² increases by +0.50, +0.14, +0.08 per doubling, consistent with $E\asymp N^4$.
- The largest $r$ occurs at non-primitive multiples of $ij$ ($-4\,ij$ at N = 50, $-24\,ij$ for N ≥ 100). These play
  the role of $mD_0$ in $\mathrm{SL}_2(\mathbb Z)$, and $r\asymp N$ there.
- kquat agrees with brute force (`kbrute.py quat`) at N = 8, 12, 16.

## 3. C3 (the line classes $D\in\{0,4\}$)

**Tried.**
- **Upper bound.** If $g^{-1}g'=\pm$(unipotent fixing $v$), the pair lies on one progression
  $\{g:gv=w\}=g_0+\mathbb Z\,w(Jv)^T$ of step $|v||w|$. This gives
  $\sum_{D\in\{0,4\},M\ne0}r\ll N^2\log^2N$, and with F4, $\ll N^{3+\varepsilon}$ for $\sum r^2$. Re-derived, OK.
- **$D=0$ exactly.** For primitive rank-one $E=w(Jv)^T$ we have
  $\langle E,h\rangle=\mathrm{tr}(\mathrm{adj}(E)h)=(J^Tw)\cdot(hv)$, which is $0$ iff $hv=\pm w$. So for $M=tE$ the
  integer points of $X_M$ are exactly the two progressions $\pm\{g:gv=w\}$, and $r(tE)\approx2(2R/L-|t|)_+$ with
  $L=|v||w|$. In particular $r(mE_{11})=2\#\{a:a^2+2<N^2,\ (m-a)^2+2<N^2\}\approx2(2N-|m|)$, giving
  $\sum_m r(mE_{11})^2\approx\frac{64}3N^3$ (measured: $20.86N^3$ at N = 100 and $21.09N^3$ at N = 200). So the
  lower bound $\gg N^3$ holds.
- **Side statement off by a factor 2** (STATUS 8.5: "the same holds for $M=\begin{pmatrix}2&m\\0&2\end{pmatrix}$").
  Only one unipotent line, $\{\begin{pmatrix}1&b\\0&1\end{pmatrix}\}$, lies on $X_M$; the sign-flipped line does not
  (there $M-h$ has determinant 9). So $r(2I+mE_{12})=(2N-|m|)+(\text{extra lines through }M/2)$, which for most $m$
  is about $2N-|m|$, not $2(2N-|m|)$. The extra lines matter for small $|m|$: for even $m$, $M=2h$ with
  $h=\begin{pmatrix}1&m/2\\0&1\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)$, and every unipotent line through $h$
  contributes. Exact values, written as $r$ / line count:

| m | 1 | 2 | 3 | 12 | 25 | 96 | 150 |
|---|---|---|---|---|---|---|---|
| N = 100 | 294 / 198 | 1091 / 197 | 276 / 196 | 533 / 187 | 174 / 174 | 107 / 103 | 49 / 49 |
| N = 200 | 646 / 398 | 2435 / 397 | 596 / 396 | 1217 / 387 | 402 / 374 | 347 / 303 | 265 / 249 |

  Here $\sum_mr(2I+mE_{12})^2/N^3$ is 16.50 at N = 100 and 13.33 at N = 200, falling toward the single-line value
  $16/3$. Even the single line alone gives $\sum_m(2N-|m|)^2\approx\frac{16}3N^3$, so the lower bound is unaffected.

**NUMERICAL** (`energy`, `sweep_split.sh`). The table gives $\sum r^2/N^3$ per class; the last two columns split
the $D=4$ class by whether $M\in2\mathbb Z^4$ (i.e. $M=2h$, $h\in\mathrm{SL}_2(\mathbb Z)$).

| N (F) | E/#² | D=0 | D=4 | D=4, $M\in2\mathbb Z^4$ | D=4, $M\notin2\mathbb Z^4$ |
|---|---|---|---|---|---|
| 25 | 8.3917 | 245.4 | 440.5 | | |
| 40 | 8.7929 | 257.4 | 480.3 | 356.2 | 124.1 |
| 50 | 8.9425 | 262.6 | 490.8 | 363.6 | 127.2 |
| 75 | 9.1772 | 275.8 | 511.7 | | |
| 100 | 9.3073 | 282.9 | 517.5 | 382.6 | 134.9 |
| 125 | 9.3910 | 284.2 | 509.1 | | |
| 150 | 9.4507 | 286.6 | 503.2 | 370.5 | 132.7 |
| 175 | 9.5008 | 288.8 | 498.9 | | |
| 200 | 9.5316 | 289.2 | 491.0 | 360.1 | 130.9 |

| N (S) | E/#² | D=0 | D=4 | D=4, $M\in2\mathbb Z^4$ | D=4, $M\notin2\mathbb Z^4$ |
|---|---|---|---|---|---|
| 20 | 8.1189 | 533.8 | 970.2 | | |
| 40 | 8.5811 | 566.9 | 1043.4 | 772.2 | 271.2 |
| 80 | 8.9317 | 597.0 | 1074.3 | 794.1 | 280.2 |
| 120 | 9.0681 | 605.6 | 1043.0 | 766.9 | 276.1 |
| 160 | 9.1412 | 612.7 | 1018.9 | | |

- **Both classes are $\Theta(N^3)$ throughout.** First moments: $\sum r/(N^2\log^2N)$ drifts down from 28.0 to 23.4
  ($D=0$) and from 28.6 to 23.6 ($D=4$) over N = 25-200, consistent with $\ll N^2\log^2N$.
- **$D=0$ rises monotonically.** The local slope is 3.03 for N = 100 to 200. HEURISTIC limit, from
  $r(tE)\approx2(2N/L-|t|)$: $\frac{64}3\big(\sum_{v\text{ prim}}|v|^{-3}/2\big)^2=\frac{64}3\big(2\zeta(\frac32)\beta(\frac32)/\zeta(3)\big)^2\approx301$.
- **$D=4$ is pre-asymptotic.** The ratio peaks near N = 100 and then falls (local slope 2.92 for N = 100 to 200,
  and 2.92 for S from 80 to 160). The $M\notin2\mathbb Z^4$ part is flat (about $131N^3$ for F, $276N^3$ for S). The
  rise and fall sit entirely in $M=2h$, where $r(2h)$ collects every unipotent line through $h$, which is large
  for small $h$. Consequences:
  - the constant "≈ 491N³" (STATUS 8.5, 8.9) is a snapshot, not a limit;
  - the global slope "3.00" in STATUS 9 averages a rise and a fall.

  Nothing here contradicts the rigorous bounds $cN^3\le\cdot\le N^{3+\varepsilon}$.
- **BK's "around $N^4$" for $\det M=0$** (l.1967-1968) is indeed too high, as STATUS says. A typical rank-one $M$
  with $\|M_0\|\asymp N$ has $r=O(1)$, and the class is $\asymp N^3$.

## 4. Corrections for STATUS (none affects a theorem)

1. **8.5.** "The same holds for $M=\begin{pmatrix}2&m\\0&2\end{pmatrix}$" is wrong by a factor 2: one line, so
   $r\approx2N-|m|$ plus extra lines at small $|m|$. The lower bound $\gg N^3$ stands.
2. **8.5, 8.9 and 9.** The $D=4$ constant "≈ 491N³" and the slope "3.00" are pre-asymptotic. The ratio is falling
   at N ≥ 100, driven by $M\in2\mathbb Z^4$.
3. **8.4.** For $D=0$ the right side $-p^2$ never vanishes, so "vanishes only if $D\in\{0,4\}$" should read "only
   if $D=4$".
4. **F4 context.** $\max_{M\ne0}r=r(\pm2I)=\frac6\pi N\log N+O(N)$. In 8.7, "such $r$ are $\asymp N$" holds for
   fixed $m$, but $\max_mr(mD_0)$ grows ($8.6N$ at N = 100, $11.1N$ at N = 200).
5. **Sections 6 and 10.** $X(1/3)$ is between 91% (N = 3200) and 99.6% (N = 100) of $\mathcal S_N$, and
   $(\#X(1/3))^2>N^{11/3}$ until about $N\sim10^{24}$. The deep-part question cannot be explored numerically.
6. **BK slips for a write-up.**
   - The (6.21) sign error (counterexample in 1.2).
   - The exponent typo at l.2316.
   - "1-periodic" at l.2470.
   - Lemma 6.6 needs dyadic shells.
   - The whole ball has $O(N^2\log N)$ slabs.
7. **C2 over totally real fields.** Take the slab constant $c\asymp2^{-[F:\mathbb Q]}$.

## 5. Independent reproduction of STATUS Section 9

The killer code uses its own enumeration (extended gcd per primitive first row, exact membership test), an exact
symmetry reduction (the dihedral group of order 8 acting on first rows; results identical across reduction levels),
and uint32 accumulators.
- E matches STATUS Section 9 exactly at N = 40, 100, 200 (F) and N = 7, 20, 40, 80, 160 (S). Examples: 786,888,180
  (40 F), 548,088,523,572 (200 F), 570,319,088,244 (160 S).
- E matches brute force (`kbrute.py`) at N = 5, 7, 9, 11 (F) and 3, 5, 7 (S).
- New values:

| N | 25 F | 50 F | 75 F | 125 F | 150 F | 175 F | 120 S |
|---|---|---|---|---|---|---|---|
| E | 114,881,748 | 1,955,586,372 | 10,343,389,860 | 82,112,348,484 | 171,494,679,540 | 320,947,820,916 | 178,599,311,412 |

## 6. Reproduce

```bash
cd targets/sl2-energy/code/killer
gcc -O3 -march=native -fopenmp -o kenergy kenergy.c -lm
gcc -O3 -march=native -fopenmp -o kquat kquat.c -lm
python3 symcheck.py          # symbolic identities: det(X+Y), corrected (6.21) + counterexample, divisor lemma,
                             # D in {0,4}, lem:slab trace bound, KAK formulas, quaternion norm (about 100 s)
./sweep_energy.sh            # E, classes, max r (F: N=25..200; S: N=20..160)
./sweep_split.sh             # D=4 split (M in 2Z^4 or not)
./sweep_x.sh                 # #X(kappa), N=100..3200
./sweep_misc.sh              # slab/F2, F3 ratios, families, layers, cocompact energy and slabs
python3 kbrute.py sl2 9 F; python3 kbrute.py quat 16    # brute-force validation
```

Outputs go to `/agent/work/sl2energy/killer/` (copied to `code/killer/runs/`). The biggest runs (N = 200 F energy,
N = 3200 xcount) take a few minutes on 4 threads.
