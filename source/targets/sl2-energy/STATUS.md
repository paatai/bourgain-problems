# sl2-energy: deep status (additive energy of the norm ball S_N in SL_2(Z))

Written 2026-12-05 by the deep-status worker (role: prompts/DEEP_STATUS.md).
Catalog ID: AX2-033 (catalog/arxiv_part2.md). Source: J. Bourgain, A. Kontorovich, "Beyond Expansion IV: Traces of Thin
Semigroups", arXiv:1310.7190 (v1 2013-10-27, v2 2017-03-28, v3 2018-04-10); Discrete Analysis 2018:6 (27 pp.),
doi:10.19086/da.3471, Zbl 1428.11128. Local TeX: v3 at /agent/work/arxiv/txt/1310.7190v3.txt (every "l." below refers
to this file unless marked v1); v1 source at /agent/work/sl2energy/v1/ATraces19.tex (downloaded for this pass).
Scripts: targets/sl2-energy/code/ (energy.c, brute.py, fit.py, sweep.sh); raw outputs in /agent/work/sl2energy/runs/.

Notation. BK = the source. $\mathcal S_N=\{\gamma\in\mathrm{SL}_2(\mathbb Z):\|\gamma\|<N\}$; $E(A)=\#\{a_1+a_2=a_3+a_4\}$
(ordered quadruples); for $M\in\mathbb Z^{2\times2}$, $r(M)=\#\{g\in\mathcal S_N: M-g\in\mathcal S_N\}$ (BK's $\mathcal N_N(M)$);
$D=\det M$; $\langle X,Y\rangle=\mathrm{tr}(X\,\mathrm{adj}\,Y)=x_{11}y_{22}+x_{22}y_{11}-x_{12}y_{21}-x_{21}y_{12}$;
$J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $D_0=\mathrm{diag}(1,-1)$; $\mathrm{cont}(M)$ = gcd of the entries, $M_0=M/\mathrm{cont}(M)$.

## 0. Verdict

**STILL OPEN. Nobody has proved $E(\mathcal S_N)\ll N^{4+\varepsilon}$, and no published bound for the full ball
beats the trivial $N^{5+\varepsilon}$. This pass adds three cheap new observations (all unaudited), including a
full-set bound $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$.**

1. **Literature.** I checked 13 citing records (8 with arXiv sources, all grepped), the 2019 survey that cites BK, a
   bulk scan of the 704 arXiv abstracts containing "additive energy", targeted queries and web searches (Section 2).
   Nobody restates, proves or improves the conjecture. The most recent statement of openness is BK v3 itself
   (2018): "While we are not able to prove this full conjecture, \thmref{theorem1.32} will be a sufficiently strong
   substitute in our applications." A likely reason for the silence: in v1 the conjecture was the input for the
   exponent of distribution $1/3-\eta$ and for $R=4$ almost primes. v3 gets both unconditionally from the excised
   Theorem 1.32, so BK's applications no longer need it.
2. **Best published result:** BK's Theorem 1.32. After deleting fewer than $N^{2-\kappa}$ elements the energy is
   $\ll N^{4+2\kappa+\varepsilon}$. BK state that their method needs the deletion (Remark l.2386, quoted in 1a).
3. **New in this pass (desk-checked, NOT audited, so not PROVED under PROTOCOL):**
   - (a) $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$ for the full ball. The proof layers BK's own excision and adds a
     divisor bound (Section 6). The one-step version gives $N^{9/2+\varepsilon}$.
   - (b) The sections $\{g:\det g=1,\ \langle M,g\rangle=\det M\}$ contain rational lines only when
     $\det M\in\{0,4\}$. These two classes together contribute between $cN^3$ and $N^{3+\varepsilon}$ (Section 8.5).
     So the configurations in BK's Remark are not the difficulty: BK's "around $N^{4}$" for rank-one $M$ is too
     high by a factor $N$. The conjecture is equivalent to the bound for the generic class, which carries about 88% of
     the energy in the numerics.
   - (c) BK's method gives the sharp bound $N^{4+\varepsilon}$ for every cocompact arithmetic Fuchsian group, where
     every slab holds at most one point (Section 7). So unipotent elements are exactly what makes the method fail.
4. **Numerics** (exact counts: Frobenius norm up to N = 200, sup norm up to N = 160). $E/(\#\mathcal S_N)^2 = 9.53$ at
   N = 200, and the increments per doubling of N shrink (0.64, 0.42, 0.27). The best fit is $9.90-14.1N^{-0.69}$,
   which is much better than a fit with a $\log N$ term. So $E\asymp N^4$ with no visible logarithm (Section 9).
   NUMERICAL.
5. **40-hour outlook.** The full conjecture is not plausible in 40 hours: it needs a new way to glue decoupling with
   arithmetic counting on the line-rich part. An improvement for the full set already exists as a sketch (3a).
   Writing it up and auditing it is realistic; pushing below 13/3 is possible but uncertain (Section 11). Item (3c) is
   a clean side result.

## 1. Source statements (verbatim)

### 1a. v3 (TeX)

Theorem 1.32 (Section 1, l.704-716; the main theorem's proof "is based on" it, l.702):
```
\begin{theorem} \label{theorem1.32}
Let $\cS_{N}=\{\gamma \in \SL_2(\mathbb Z): \Vert\gamma\Vert < N\}$.
For any sufficiently small $\kappa>0$ and $\gep>0$, there is a subset $\cS_N' \subset \cS_N$ satisfying
\be\label{eq:AddEn} %{1.33}
|\cS_N \setminus \cS_N'|< N^{2-\kappa},
\ee
having additive energy
\be\label{1.34}
E(\cS_N')=\#\{(\gamma_1, \gamma_2, \gamma_3, \gamma_4)\in (\cS_N')^4: \gamma_1+ \gamma_2= \gamma_3+ \gamma_4 
\} \ll N^{4+2\kappa+\gep}.
\ee
\end{theorem}
```

Section 6 ("\section{Proof of \thmref{theorem1.32}}\label{sec:AddEn}", l.1930), set-up (l.1932-1951):
```
Recall our notation 
$$
\cS_{N}=\{\g\in\SL_{2}(\Z):\|\g\|<N\},
$$ 
and for an integer matrix $M\in M_{2\times2}(\Z)= \Z^{4} $, set
$$
\cN_{N}(M) \ : = \
\sum_{\g,\g'\in\cS_{N}}\bo_{\{\g+\g'=M\}}
.
$$
This is the number of representations of $M$ as a sum of two elements of $\cS_{N}$.
The additive energy of $\cS_{N}$ is the square of the $L^{2}$ norm of $\cN_{N}$:
$$
E(\cS_{N}) \ := \
\#\{\g_{1},\g_{2},\g_{3},\g_{4}\in\cS_{N} \ : \
\g_{1}+\g_{2}=\g_{3}+\g_{4}
\}
\ = \
\sum_{M\in \Z^{4}}\cN_{N}(M)^{2}.
$$
```

Remark (l.1952-1972; lines starting with % are TeX comments, not displayed in the paper):
```
\begin{rmk}
\begin{itemize}
\item
When $M=\mattwos 0000$, we clearly have 
$$
\cN_{N}(M)=|\cS_{N}|\asymp N^{2},
$$ 
so this one term already contributes $N^{4}$ to the energy. 
\item 
If $M=\mattwos1000$, then the number of representations, $\cN_{N}(M)$, is of order $N$, since for all $n\ll N$,
\be\label{eq:Mmany}
\mattwo n1{-1}0-\mattwo {n-1}1{-1}0\ = \ M.
\ee
%{\color{red}**** NOT really; need  $\det M=0$ ***}
%Any conjugate of $M$ will have roughly a similar number of representations, and hence these also contribute a total of $N^{4}$ to the energy, since $\cN_{N}(M)^{2}\asymp N^{2}$, and there are $|\cS_{N}|\asymp N^{2}$ conjugates.
Such $M$'s have determinant zero, and we show below that this is the key feature allowing \eqref{eq:Mmany}. There are 
about $N^{2}$ such $M=\mattwos abcd$ (since once we fix $|a|,|d|\le N$,  there are only $N^{\vep}$ values for $b,c$ satisfying $ad=bc$), and each contributes $\cN_{N}(M)^{2}\asymp N^{2}$ to the energy, for a net contribution of around $N^{4}$.
\item
Generically, we expect $\cN_{N}(M)$ to be of size $N^{\vep}$, which again would contribute $N^{4}$ to the energy, since there are this many generic $M$.
\end{itemize}
\end{rmk}
```

Conjecture and the sentence after it (l.1974-1982):
```
It is thus reasonable to make the following
\begin{conj}\label{conj:addEn}
The additive energy of $\SL_{2}(\Z)$ is as small as possible,
$$
E(\cS_{N})\ll N^{4+\vep}.
$$
\end{conj}

While we are not able to prove this full conjecture, \thmref{theorem1.32} will be a sufficiently strong substitute in our applications.
```

Remark after the proof of Theorem 1.32 (l.2385-2389):
```
\begin{rmk}
While we believe \conjref{conj:addEn} for the full set $\cS_{N}$, our use of $L^{2}$-decoupling makes it absolutely essential to excise certain regions of $\cS_{N}$, leaving only $\cS_{N}'$. Indeed, the region responsible for \eqref{eq:Mmany}, that is,  having $\gt\approx0, \ \vf\approx 0$, already contributes  $N^{3}$ to the energy of its slabs;
together with an extra loss of size $N^{2}$ on the right side of \eqref{6.9}, this would  give an unacceptable net contribution of $N^{5}$ to the energy.
\end{rmk}
```

Ingredients used in Sections 5-7 (exact statements are in the TeX): Lemma lem:slab (l.2065-2090), the set (6.22)
(l.2212-2229), Lemma (6.23) $|\mathcal S_N\setminus\mathcal S_N'|\ll N^{2-\kappa_1+\varepsilon}$ with proof (l.2231-2331),
the spacing claim (l.2332-2349), Corollary (6.25) (l.2351-2359), Theorem thm:L2 = (6.9) (l.2363-2368) and its
proof (l.2391-2509). The proof uses "\cite[Therem 1.1]{Oh2016}" = C. Oh, "Remarks on Wolff's inequality for
hypersurfaces", arXiv:1602.05861 (l.2708-2711), with $p=4$, $\delta\asymp N^{-2}$.

### 1b. v1 (TeX source ATraces19.tex, 2013-10-27)

Conjecture (v1 l.908-922; v1 l.923-937 are a `\begin{comment}` block, not displayed, holding a "twisted" variant):
```
\begin{conj}[Additive Energy in $\SL_{2}(\Z)$]\label{conj:AddEn}
For any $\vep>0$,
%$$%
\be\label{eq:AddEn}
\#\{\g_{1},%\g_{2},\g_{3},
\dots,
\g_{4}\in\SL_{2}(\Z):\|\g_{j}\|<N,\ \text{ and } \ 
\g_{1}+\g_{2}=\g_{3}+\g_{4}
\}
\ll%_{\vep}
N^{4+\vep}
,
%$$%
\ee
as $N\to\infty$.
```
- v1 l.940: "If true, this conjecture is sharp, in the sense that the exponent $4$ in \eqref{eq:AddEn} cannot be
  replaced by a smaller number (since the diagonal $\g_{1}=\g_{3},$ $\g_{2}=\g_{4}$ already contributes at least
  $N^{4}$  terms to the count)."
- v1 abstract (l.80): "Furthermore, we obtain the improved exponent $\ga<1/3$, conditioned on a conjecture about the
  additive energy of $\SL_{2}(\Z)$."
- v1 acknowledgements (l.1058): "Thanks also to Michael Rubinstein for numerics in support of Conjecture
  \ref{conj:AddEn}." (These numerics are not published; I have not seen them.)
- The v1 source has a commented-out appendix heading "%\section{On the Additive Energy Conjecture}" (l.3382) and a
  commented-out sentence promising to "sketch some partial progress towards the conjecture" (l.941-945). Neither is
  displayed in any version.

### 1c. Normalisation (the user's "which norm?")

- BK never specify $\|\cdot\|$. In the decoupling proof (l.2393-2400) they use
  $\begin{pmatrix}a&b\\c&d\end{pmatrix}\mapsto(\frac{a+d}2,\frac{a-d}2,\frac{b-c}2,\frac{b+c}2)$ with the Euclidean norm
  of $\mathbb R^4$, which equals $\|A\|_F/\sqrt2$. So the working norm is Frobenius, up to a constant, while the KAK
  coordinates use $e^t\approx$ operator norm. The (6.22) definition writes $\|A\|\le N$ (non-strict).
- The conjecture does not depend on the norm. If $\mathcal B_N$ is the ball $\{\gamma:\|\gamma\|'<N\}$ for another norm,
  then $\mathcal S_{N/C}\subset\mathcal B_N\subset\mathcal S_{CN}$, and $E$ is monotone under inclusion.
- Since $\mathcal S_N=-\mathcal S_N$, $E$ also counts $\gamma_1-\gamma_2=\gamma_3-\gamma_4$ (v1 l.2672-2687 uses differences).
- $\#\mathcal S_N\sim 6N^2$ for the strict Frobenius ball (239,796 = 5.995·200² in our count) and
  $\sim(96/\pi^2)N^2$ for $\max|\text{entry}|\le N$ (249,780 = 9.757·160²).

## 2. Searches done (all 2026-12-05)

- **Citations.** Semantic Scholar citations of doi:10.19086/da.3471 and of arXiv:1310.7190 gave identical lists of
  13 records: arXiv 2611.15685 (2026, periodic measures on SL_2(Z)\SL_2(R)), 2411.18782 (2024, spanning trees and
  continued fractions), 2401.01860 (2024, reciprocity obstructions in semigroup orbits in SL(2,Z)), 2201.10955 (2022,
  length sets of subarithmetic hyperbolic manifolds), 2103.14594 (2021, local-global conjecture for commutator traces),
  1704.02640 (2017, continued fractions in function fields), 1606.06325 (2016, applications of thin orbits),
  1406.1375 (2014, levels of distribution and the affine sieve). Records without arXiv id: B. Sury, K. Verma, "On
  Some of Jean Bourgain's Work", Resonance 24(5) (2019) 535-546, doi:10.1007/s12045-019-0808-2; "On trace sets of
  restricted continued fraction semigroups" (2020); an Oberwolfach Arbeitsgemeinschaft report on thin groups and
  super-approximation (2020); two thesis records with truncated titles.
  - I downloaded the sources of all 8 arXiv citers and grepped them for "energy", "1310.7190" and "Beyond Expansion
    IV". All cite BK for traces or levels of distribution. None states the energy conjecture or gives any bound for
    $E(\mathcal S_N)$.
  - The Sury–Verma survey (free full text, grepped for energy/trace/conjecture) summarises BK's trace results and the
    local-global conjecture for traces. It does not mention the energy conjecture.
- **arXiv API**, exact queries and hit counts:
  - `abs:"additive energy" AND abs:SL` → 0;
  - `abs:"additive energy" AND (abs:matrices OR abs:matrix)` → 22, none relevant;
  - `abs:"additive energy" AND abs:"SL_2"` → 0;
  - `all:"Bourgain" AND all:"Kontorovich" AND abs:energy` → 1 (BK itself).
  - Bulk download of all 704 records matching `abs:"additive energy"`, then a local keyword filter for SL_2, SL(2,
    matrices, Kontorovich, hyperboloid, thin groups and semigroups. Only BK is relevant.
  - A bulk query for abstracts on sums of matrices returned 43 records, none relevant.
- **Web searches.** Early in this pass I searched by topic; the exact strings were not logged:
  - "additive energy" with "SL_2(Z)", "SL(2,Z)" and "integer matrices";
  - the Bourgain–Kontorovich energy conjecture; "sums of SL2 matrices";
  - work of Kontorovich, Magee, Rickards, Fuchs, Hong, Zhang, Shkredov (including "Energies and structure of
    additive sets" and energies of SL_2 sets), Rudnev and Browning, combined with additive energy / SL_2;
  - a MathOverflow search for additive energy of SL_2(Z).

  Nothing on the full conjecture turned up. Exact strings later in the pass:
  - `additive energy cocompact lattice quaternion algebra norm one elements decoupling Bourgain Kontorovich`
    (no energy result for quaternion lattices; hits 2111.09923, 1507.07993, 2207.12684 and the Bourgain–Demeter
    decoupling paper, none on additive energy of lattices in SL_2(R));
  - `"additive energy" "SL_2(Z)" OR "SL(2,Z)" full set bound N^{13/3} OR "N^{9/2}" matrices norm ball`
    (irrelevant hits);
  - `additive energy integer points hyperboloid x^2+y^2-z^2-w^2=1 indefinite quadratic form decoupling bound arXiv`
    (hits 1611.00720, 2207.00652, 2105.06925, 1902.03450: discrete restriction and decoupling for graphs of quadratic
    forms, and energies on spheres; none treats the level set det = 1);
  - `"On some of Jean Bourgain's work" 2019 additive energy SL_2(Z) thin semigroups Kontorovich` (found the survey
    above).
- **Related papers read for relevance:**
  - Y. Jing, S. Wu, "Near diagonal additive energy bound for points on algebraic surfaces", arXiv:2608.14467 (2026)
    (Section 5);
  - arXiv:1611.00720 (indefinite quadratic graphs; the lower bound coming from isotropic subspaces);
  - arXiv:2403.16563 (counting on ternary quadratic forms);
  - counting on one-sheeted hyperboloids (Oh–Shah);
  - arXiv:2609.21460 (unrelated).
- **Source reading.** v3 Section 6 read in full (l.1928-2510) and v1 Sections 1 and 6 read.

## 3. Status entry (PROTOCOL format)

### AX2-033  sl2-energy: additive energy of SL_2(Z) is minimal, E(S_N) << N^{4+eps}  -- STATUS: STILL OPEN
- Evidence:
  - The conjecture is conj:addEn in BK, arXiv:1310.7190v3, Section 6 (Discrete Analysis 2018:6,
    doi:10.19086/da.3471). It was first stated in v1 (2013-10-27) as conj:AddEn, where it was used conditionally.
  - Best published partial result: BK Theorem 1.32 (2018). For small $\kappa>0$ there is
    $\mathcal S_N'\subset\mathcal S_N$ with $|\mathcal S_N\setminus\mathcal S_N'|<N^{2-\kappa}$ and
    $E(\mathcal S_N')\ll N^{4+2\kappa+\varepsilon}$.
  - No later paper proves, improves or restates it, and none gives a bound for the full $\mathcal S_N$. The trivial
    bound is $N^{5+\varepsilon}$.
  - New, unaudited, this file: $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$ (Section 6).
- What remains (if partial): the full conjecture. Equivalent forms (Sections 6, 8):
  - $\sum_{\det M\notin\{0,4\}} r(M)^2\ll N^{4+\varepsilon}$;
  - for every $\kappa>0$, $E(X(\kappa))\ll N^{4+O(\kappa)}$, where $X(\kappa)=\mathcal S_N\setminus\mathcal S_N'(\kappa)$
    is the line-rich set.
- Searches done: Section 2 (citation records with all 8 arXiv citer sources grepped, the 2019 survey, arXiv API
  queries and a bulk abstract scan, web searches including MathOverflow, v1 and v3 sources).
- Most recent source confirming openness: BK v3 (2018-04-10; journal 2018). Two quotes:
  - "While we are not able to prove this full conjecture, \thmref{theorem1.32} will be a sufficiently strong
    substitute in our applications."
  - (l.2386) "While we believe \conjref{conj:addEn} for the full set $\cS_{N}$, our use of $L^{2}$-decoupling makes it
    absolutely essential to excise certain regions of $\cS_{N}$, leaving only $\cS_{N}'$."

  No later source mentions the conjecture.

## 4. State of the art for the FULL ball $\mathcal S_N$

| bound | where it comes from | tag |
|---|---|---|
| $E(\mathcal S_N)\ge 3(\#\mathcal S_N)^2-3\#\mathcal S_N\asymp N^4$ | trivial solutions $\gamma_3=\gamma_1$; $\gamma_3=\gamma_2$; $\gamma_2=-\gamma_1,\gamma_4=-\gamma_3$ | elementary |
| $E(\mathcal S_N)\ll N^{5+\varepsilon}$ | $\max_{M\neq0}r(M)\ll N^{1+\varepsilon}$ (divisor identity, Section 8.4); not stated in BK | PLAUSIBLE (elementary) |
| $E(\mathcal S_N)\ll N^{9/2+\varepsilon}$ | Theorem 1.32 with $\kappa=1/4$, plus the trivial bound on the $N^{7/4}$ deleted points | PLAUSIBLE (this file) |
| $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$ | layered excision (Section 6) | PLAUSIBLE (this file, unaudited) |
| excised: $E(\mathcal S_N')\ll N^{4+2\kappa+\varepsilon}$, $\lvert\mathcal S_N\setminus\mathcal S_N'\rvert<N^{2-\kappa}$ | BK Theorem 1.32 | PROVED (published 2018) |

Theorem 1.32 says "sufficiently small $\kappa$". I checked that no step of its proof uses smallness:
- Lemma (6.23) gives $N^{2-\kappa_1+\varepsilon}$ in each of its three cases for every fixed $\kappa_1\in(0,1)$;
- the spacing claim and Corollary (6.25) are valid for any $\kappa_1$;
- the decoupling step does not involve $\kappa$.

Lower-bound configurations and their contributions are in the table of Section 8.9.

## 5. BK's method, and why it must excise

1. **Algebra.** $\det(X+Y)=\det X+\det Y+\langle X,Y\rangle$. For $A,B\in\mathrm{SL}_2$ this gives
   $\det(A-B)=2-\mathrm{tr}(A^{-1}B)$. So $A-B$ has rank one exactly when $A^{-1}B$ is unipotent. These are the lines
   in $\mathrm{SL}_2(\mathbb R)$, and BK's example (eq:Mmany) is one of them.
2. **Slabs** (Lemma lem:slab). Write $A=k_\theta a_t k_\varphi$ and take windows $c/N$, $c$, $c/N$ in
   $(\theta,t,\varphi)$. Then $\mathrm{tr}(A_1^{-1}A_2)=2+O(c^2)$, so the integer $\det(A_1-A_2)$ is $0$. Hence each
   of the $O(N^2)$ slabs $\mathcal S_{N,\alpha}$ meets $\mathcal S_N$ in collinear points.
3. **Excision.** (6.22) keeps $A$ only if $|k|\min(|k_1a+k_2b|,|k_1a+k_2c|)>N^{1-\kappa_1}$ for all
   $0<|k|<N^{1-\kappa_1}$. By (6.23) at most $N^{2-\kappa_1+\varepsilon}$ points are removed. For kept $A,B$ in one
   slab, $\|A-B\|\gg N^{1-\kappa_1}$ (l.2332-2349), so a slab holds $\ll N^{\kappa+\varepsilon}$ kept points (6.25).
   (The identity printed as (6.21) has a sign slip; the correct form $rv_1=(av_2-cv_1)(br-as)$ gives the same bound.)
4. **Decoupling.** On the scale $N$, $\mathrm{SL}_2(\mathbb R)$ is the hyperboloid $x^2-y^2+z^2-w^2=1$, which lies
   within $1/N$ of the cone $x^2-y^2+z^2-w^2=0$. Oh's $\ell^4$ decoupling for this cone, with caps of angular size
   $1/N$, has constant $N^{1/2+\varepsilon}$. In energy form this is (6.9):
   $E(A)\ll N^{2+\varepsilon}\sum_\alpha E(A\cap\mathcal S_{N,\alpha})$. The proof (l.2391-2509) works for every
   subset $A$ of a dyadic shell $\{\|\gamma\|\asymp N\}$, not only for $\mathcal S_N'$.
5. **Conclusion.** $E(\mathcal S_N')\ll N^{2+\varepsilon}\cdot N^{2\kappa}\#\mathcal S_N'=N^{4+2\kappa+\varepsilon}$.

**Why excision is forced** (BK's Remark, quoted in 1a). In the cusp region ($\theta\approx0$, $\varphi\approx0$) a
slab can contain about $N$ collinear points, and the slab energies there sum to about $N^3$. The factor $N^2$ in
(6.9) then gives $N^5$.

The factor $N^2$ cannot be improved for general sets, and the reason is geometric. The cone (signature (2,2)) contains
2-planes; in matrix coordinates these are the rank-one matrices with a fixed column space, or with a fixed row space.
$K$ equally spaced points on a line inside such a plane, one per cap, have energy $\asymp K^3$ against $K$ for the
singletons. With $K\asymp N$ this is exactly the loss $N^2$ (the standard isotropic-subspace example). The long lines
of $\mathcal S_N$ are unipotent cosets $g_0+\mathbb Z\,w(Jv)^T$, and they lie next to these planes. So the arithmetic
concentration and the analytic loss happen in the same place.

Note that the true contribution of collinear quadruples is only $N^{3+o(1)}$ (Section 8.5). So (6.9) loses a full
factor $N$ on $\mathcal S_N$ itself, and the decoupling estimate, not the configuration, is what fails.

**A newer related tool.** Jing–Wu, arXiv:2608.14467 (2026), Theorem main-thm (main.tex l.313-329):
```
Let $F:\ZR^3\to\ZR$ be a polynomial that is irreducible over $\ZR$.
Define 
\begin{equation}
\label{quantifier}
    \Lambda_{F}(X) = \max\left\{1, \,\sup_{\ell \text{ an affine line in }Z(F)}\#(X\cap\ell)\right\}
\end{equation}
to quantify the extent to which $X$ concentrates on lines in $Z(F)$.

If $\deg F\geq2$, then for any $\e>0$, there exists a constant $C_\e$ depending only on $\e$ and the degree of $F$ such that
\begin{equation}
\label{main-esti}
    E(X)\leq C_{\e}\Lambda_{F}(X)(\#X)^{2+\e}
\end{equation}
for all finite $X\subset Z(F)$.
```
This covers surfaces in $\mathbb R^3$ only. $\mathrm{SL}_2(\mathbb R)\subset\mathbb R^4$ is a 3-fold, and no 3-fold
analogue is known to me.

Applied to a trace slice: for $t\notin\{\pm2\}$, $T_t=\{\gamma\in\mathcal S_N:\mathrm{tr}\,\gamma=t\}$ lies on the
irreducible quadric $\{x^2+bc=t^2/4-1\}$. This quadric has no rational lines ($t^2-4$ is not a square), so
$\Lambda=1$ and $E(T_t)\ll(\#T_t)^{2+\varepsilon}$ (PLAUSIBLE, direct application). The difficulty, however, is in the
additive relations across different slices.

## 6. New (unaudited): $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$ for the full ball

**Claim** (PLAUSIBLE, desk-checked, needs AUDIT). For every $\varepsilon>0$, $E(\mathcal S_N)\ll_\varepsilon N^{13/3+\varepsilon}$.

**Ingredients.** Let $\mathcal S'(\kappa)$ be BK's set (6.22) with exponent $\kappa$ in place of $\kappa_1$, and put
$X(\kappa)=\mathcal S_N\setminus\mathcal S'(\kappa)$, which decreases in $\kappa$.
- (F1) $\#X(\kappa)\ll N^{2-\kappa+\varepsilon}$ for each fixed $\kappa\in(0,1)$ (BK Lemma (6.23); see Section 4).
- (F2) If $A\neq B$ are both in $\mathcal S'(\kappa)\cap\mathcal S_{N,\alpha}$, then they lie on one line and
  $\|A-B\|\gg N^{1-\kappa-\varepsilon}$ (BK l.2332-2350).
- (F3) For every $P\subset\mathcal S_N\cap\{N/2\le\|\gamma\|<N\}$:
  $E(P)\ll N^{2+\varepsilon}\sum_\alpha E(P\cap\mathcal S_{N,\alpha})$ (the proof of BK Theorem 6.9).
- (F4) $\max_{M\ne0}r(M)\ll N^{1+\varepsilon}$ (Section 8.4).
- (F5) $E(A_1\cup\dots\cup A_k)\le k^3\sum E(A_i)$ ($E^{1/4}$ is an $L^4$ norm of an exponential sum).

**Proof sketch.** It suffices to treat one dyadic shell, since the ball is a union of $O(\log N)$ shells and (F5)
costs $(\log N)^3$.
1. Let $\kappa_j=j\varepsilon_0$ for $0\le j\le K=1/(3\varepsilon_0)$. Split the shell into
   $P_0=\mathcal S'(\kappa_1)$, $P_j=X(\kappa_j)\setminus X(\kappa_{j+1})$ for $1\le j<K$, and $X_K=X(1/3)$.
2. Every point of $P_j$ is in $\mathcal S'(\kappa_{j+1})$. By (F2), $\#(P_j\cap\mathcal S_{N,\alpha})\ll N^{\kappa_{j+1}+\varepsilon}$,
   so $E(P_j\cap\mathcal S_{N,\alpha})\ll N^{2\kappa_{j+1}+2\varepsilon}\#(P_j\cap\mathcal S_{N,\alpha})$.
3. By (F3) and (F1):
   $E(P_j)\ll N^{2+2\kappa_{j+1}+3\varepsilon}\,\#X(\kappa_j)\ll N^{4+\kappa_j+2\varepsilon_0+4\varepsilon}\le N^{13/3+\varepsilon_0+4\varepsilon}$.
4. For the deep part, (F4) gives
   $E(X_K)\le(\#X_K)^2\,(1+\max_{M\ne0}r)\ll N^{2(2-1/3)}N^{1+3\varepsilon}=N^{13/3+3\varepsilon}$.
5. (F5) with $K+1=O(1/\varepsilon_0)$ pieces finishes the proof.

The one-step version (only $\mathcal S'(1/4)$ and $X(1/4)$) gives $N^{9/2+\varepsilon}$.

**Why 1/3.** On layer $j$ the decoupling bound is $N^{4+\kappa}$, while a random set of the same size would have
$N^{4-2\kappa}$, a loss of $N^{3\kappa}$. The trivial deep bound is $N^{5-2\kappa}$. The two cross at $\kappa=1/3$.
Any estimate $E(X(1/3))\ll N^{11/3-\eta}$, or more generally $E(X(\kappa))\ll N^{5-2\kappa-\eta}$ near
$\kappa=1/3$, improves the exponent to $4+(1-\eta)/3$. The conjecture itself is equivalent to
$E(X(\kappa))\ll N^{4+O(\kappa)}$ for all small $\kappa$.

**Folklore risk.** This is a one-page corollary of BK. I found it nowhere (Section 2), but someone may well know it.

## 7. New (unaudited): the cocompact arithmetic analogue is sharp

**Claim** (PLAUSIBLE, needs AUDIT). Let $B$ be a quaternion division algebra over $\mathbb Q$ with
$B\otimes\mathbb R\cong M_2(\mathbb R)$. Let $\mathcal O\subset B$ be an order and
$\Gamma=\mathcal O^1=\{x\in\mathcal O:\mathrm{nrd}\,x=1\}\subset\mathrm{SL}_2(\mathbb R)$. Then
$N^4\ll E(\Gamma\cap B_N)\ll N^{4+\varepsilon}$.

**Sketch.**
1. $\mathcal O$ is a lattice in $M_2(\mathbb R)\cong\mathbb R^4$, and $\det=\mathrm{nrd}$ is integral on it. $\Gamma$ is
   a cocompact lattice in $\mathrm{SL}_2(\mathbb R)$, so $\#(\Gamma\cap B_N)\asymp N^2$.
2. Apply the slab lemma's estimate (a statement in $\mathrm{SL}_2(\mathbb R)$) to $A_1,A_2\in\Gamma$ in one slab: the
   integer $\mathrm{nrd}(A_1-A_2)$ is small, so it is $0$. In a division algebra this forces $A_1=A_2$. Every slab
   therefore holds at most one point.
3. Lemma 6.6 applies to $f=\sum_{\xi\in\Gamma\cap\text{shell}}e(x\cdot\xi)$, which is periodic modulo the dual lattice
   $\mathcal O^*$ (replace $[0,1]^4$ by a fundamental domain in l.2470-2473). Hence
   $E\ll N^{2+\varepsilon}\cdot\#\{\alpha:\text{slab }\alpha\text{ occupied}\}\le N^{2+\varepsilon}\#(\Gamma\cap B_N)\ll N^{4+\varepsilon}$.

**Extensions** (sketched, less checked):
- Groups commensurable with $\Gamma$: use cosets and (F5); left multiplication is linear.
- Quaternion algebras over a totally real field split at exactly one real place: embed $\mathcal O$ as a lattice in
  $\mathbb R^{4n}$, decouple in the split coordinate with the others frozen, and note that
  $|N_{F/\mathbb Q}\,\mathrm{nrd}(A_1-A_2)|\ll c^2<1$ inside a slab.

So the method proves the sharp bound for every cocompact arithmetic Fuchsian group. The only arithmetic case left is
the commensurability class of $\mathrm{SL}_2(\mathbb Z)$, where unipotent lines exist. I found no trace of this in
the literature; folklore risk as in Section 6.

## 8. Reduction to quadric sections; configurations; the uniformity needed

**8.1 Exact reduction** (elementary). Since $\det(M-g)=\det M-\langle M,g\rangle+\det g$,
$$E(\mathcal S_N)=\sum_{M}r(M)^2,\qquad r(M)=\#\big(X_M(\mathbb Z)\cap B_N\cap(M-B_N)\big),\qquad X_M=\{g:\det g=1,\ \langle M,g\rangle=\det M\},$$
and $\sum_M r(M)=(\#\mathcal S_N)^2$ (checked in every run).

**8.2 Geometry.** Put $g=M/2+h$. Then $\langle M,h\rangle=0$ and $\det h=1-D/4$. The form $\det$ restricted to $M^\perp$:
- has signature (2,1) if $D<0$, so $X_M$ is a one-sheeted hyperboloid;
- has signature (1,2) if $D>0$: a two-sheeted hyperboloid for $D\in\{1,2,3\}$, a cone with vertex $M/2$ for $D=4$,
  and a one-sheeted hyperboloid for $D>4$;
- is degenerate with radical $\mathbb RM$ if $D=0$. Then the integer points lie on two lines; for $M=E_{11}$ these
  are $\{\begin{pmatrix}a&\pm1\\ \mp1&0\end{pmatrix}\}$, BK's example.

**8.3 Rational lines.** For $D\notin\{0,4\}$ the projective closure of $X_M$ is a smooth quadric of discriminant
$D(D-4)$ up to squares. $D(D-4)=(D-2)^2-4$ is a square only when $D\in\{0,4\}$, so $X_M$ contains no line through two
integer points. The integral points form at most one coset $g^*+\Lambda_M$, where $\Lambda_M=M^\perp\cap\mathbb Z^4$
has rank 3 and covolume $\|M_0\|_F$ (the primitive normal is $(m_{22},-m_{21},-m_{12},m_{11})/\mathrm{cont}(M)$).
(Elementary.)

**8.4 Divisor lemma** (PLAUSIBLE, elementary; identity verified symbolically). Write
$M=\begin{pmatrix}p&q\\s&u\end{pmatrix}$ with $p\ne0$. Every $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in X_M$ satisfies
$(pb-aq)(pc-as)=-(Da^2-pDa+p^2)$, and $d$ is fixed by the linear equation. The right side vanishes for an integer $a$
only if $D\in\{0,4\}$ (for $D=4$ it is $-(2a-p)^2$, which gives the lines). If $p=0$, replace $M$ by $JM$, $MJ$ or
$JMJ$; this preserves $\mathcal S_N$ for both norms. Hence $\max_{M\ne0}r(M)\ll N^{1+\varepsilon}$ and
$E\ll N^{5+\varepsilon}$.

**8.5 The two line classes contribute $N^{3+o(1)}$** (PLAUSIBLE, elementary, ours).

$\det(g+g')=2+\mathrm{tr}(g^{-1}g')$. So $D=4$ means $g'=g(I+t\,v(Jv)^T)$, and $D=0$ (with $M\neq0$) means the same
with $g'$ replaced by $-g'$. Here $v$ is primitive and $t\in\mathbb Z\setminus\{0\}$.

For fixed primitive $v$ and $w=gv$, the set $\{g:gv=w\}$ is one progression $g_0+\mathbb Z\,w(Jv)^T$ with step
$|v||w|$. Hence
$$\sum_{D(M)\in\{0,4\},M\ne0}r(M)\ \le\ 2\#\mathcal S_N+2\!\!\sum_{v,w\ \text{prim},\ |v||w|\le2N}\Big(1+\tfrac{2N}{|v||w|}\Big)^2\ \ll\ N^2\log^2N,$$
and with 8.4, $\sum_{D\in\{0,4\},M\ne0}r(M)^2\ll N^{3+\varepsilon}$.

Lower bound $\gg N^3$: $r(mE_{11})\approx2(2N-|m|)$, and the same holds for $M=\begin{pmatrix}2&m\\0&2\end{pmatrix}$.
Numerically the classes are $\approx289N^3$ ($D=0$) and $\approx491N^3$ ($D=4$) at N = 200, Frobenius norm.

BK's Remark gives "around $N^{4}$" for rank-one $M$. That is too high: $r(M)\asymp N$ only for $M=m\cdot$(bounded
primitive rank-one matrix), and there are about $N$ such $M$, not $N^2$. This does not affect the conjecture.

**8.6 What is needed.** $E(\mathcal S_N)=(\#\mathcal S_N)^2+O(N^{3+\varepsilon})+E_{gen}$ with
$E_{gen}=\sum_{D\notin\{0,4\}}r(M)^2$. So the conjecture is equivalent to $E_{gen}\ll N^{4+\varepsilon}$. Up to
logarithms, that is equivalent to the level-set form
$$\#\{M:\ D\notin\{0,4\},\ r(M)\ge R\}\ll N^{4+\varepsilon}R^{-2}\quad\text{for all }R.$$

Each generic $r(M)$ counts points of a coset of the rank-3 lattice $\Lambda_M$ (covolume $\|M_0\|$) on a line-free
ternary quadric, inside a lens that depends on $M$.

The circle-method heuristic is $r(M)\approx\mathfrak S(M)\,N/\|M_0\|$ for $\|M\|\le2N$ away from degenerate cases.
Summing over $M=mM_0$ gives $\asymp N^4$ with no logarithm, which matches the numerics. A proof needs this second
moment uniformly over the 4-parameter family, including sections with small $\|M_0\|$ and the lens-cut regions near
$\partial B_N\cup\partial(M-B_N)$.

**A sufficient (not necessary) condition** (PLAUSIBLE). If $r(M)\ll N^{\theta+\varepsilon}(1+N/\|M_0\|)$ for generic
$M$, then $E_{gen}\ll N^{\theta+\varepsilon}\big((\#\mathcal S_N)^2+FM\big)$, where
$FM=\sum_M r(M)N/\|M_0\|$. FM sums $N\,\mathrm{cont}(g+g')/\|g+g'\|$ over pairs in $\mathcal S_N^2$.
- $FM\ll N^{4+\varepsilon}$ is expected (CONJECTURE; it should follow from equidistribution of $\mathcal S_N$ modulo
  $q$). Numerically $FM/N^4\approx60.0,\,64.3,\,64.7,\,64.4$ at N = 40, 64, 100, 144.
- With this condition, any $\theta<1/3$ beats 13/3. The best uniform pointwise bound I can prove is $\theta=1$ (8.4).

**8.7 Large values.** The largest $r(M)$ with $\|M\|\ge N$ occur at $M=m\sigma$ with $\sigma\in\{D_0,\ \begin{pmatrix}0&1\\1&0\end{pmatrix}\}$
and their symmetric images. There $g\mapsto M-g$ preserves both norms on $X_M$, so the lens condition disappears:
- $r(mD_0)=\#\{g\in\mathcal S_N:a-d=m\}$, because $M-g=-\begin{pmatrix}d&b\\c&a\end{pmatrix}$;
- $r(mI)=\#\{g\in\mathcal S_N:\mathrm{tr}\,g=m\}$, because $mI-g=\mathrm{adj}\,g$;
- $r(m\begin{pmatrix}0&1\\1&0\end{pmatrix})=\#\{b+c=m\}$.

These are exact identities, checked at N = 100: $r(72D_0)=\#\{a-d=72\}=728$ and $r(24I)=\#\{\mathrm{tr}=24\}=192$.

Such $r$ are $\asymp N$, so BK's "Generically ... $N^{\vep}$" fails on these 1-parameter families. But they are
non-primitive with tiny $M_0$, in line with $N/\|M_0\|$, and contribute only $\asymp N^3$.

The 2-parameter conformal family $M=xI+yJ$ also has the isometry property. Among primitive $M$ it gives the largest
normalised values $q=r/(1+N/\|M_0\|)$:

| N | 40 | 64 | 100 | 144 |
|---|---|---|---|---|
| max $q$ | 15.5 | 17.4 | 22.7 | 30.7 |
| attained at $M$ | (2,10,-10,-24) | (2,16,16,34) | (24,-66,66,24) = 6(4I+11J) | (51,-79,79,51) = 51I+79J |

Whether this growth is $N^{o(1)}$ (class-number-type fluctuation) or a power is undecided (NUMERICAL). Either way,
only the level-set form matters.

**8.8 Other reformulations.**
- **As a point count.** $E$ counts points of height $\le N$ on the 8-dimensional variety
  $V=\{(g_1,g_2,g_3)\in\mathrm{SL}_2^3:\det(g_1+g_2-g_3)=1\}$. Its diagonal subvarieties and the bulk ($N^6/N^2$)
  are of the same order $N^4$: a Manin-type situation in which only an upper bound of the right order is asked.
- **Via the $\mathrm{SL}_2\times\mathrm{SL}_2$ action.** $V$ is invariant under $(g_i)\mapsto(hg_ik)$, with a
  2-dimensional quotient. Then $E=\sum_{\det(I+k_1-k_2)=1}w_N(k_1,k_2)$, where
  $w_N=\#\{g\in\mathcal S_N:gk_1,gk_2,g(I+k_1-k_2)\in\mathcal S_N\}$ and $\|k_i\|$ runs up to $N^2$. Spectral
  counting is not uniform enough there. I did not find a way to localise the difficulty in this picture.

**8.9 Configurations and contributions** (N = 200, Frobenius; unit $(\#\mathcal S_N)^2=5.750\cdot10^{10}$)

| configuration | contribution | status |
|---|---|---|
| $M=0$ ($\gamma_2=-\gamma_1$) | exactly 1 | exact |
| all trivial quadruples | $3-3/\#\mathcal S_N$ | elementary |
| rank-one $M\neq0$ (two lines) | 0.040 ($\approx289N^3$) | between $cN^3$ and $N^{3+\varepsilon}$ (8.5) |
| $D=4$ (cone, unipotent pairs) | 0.068 ($\approx491N^3$) | between $cN^3$ and $N^{3+\varepsilon}$ (8.5) |
| $D\in\{1,2,3\}$ (two-sheeted) | 0.010 | NUMERICAL |
| $D<0$ (one-sheeted) | 4.217 | NUMERICAL |
| $D>4$ (one-sheeted) | 4.196 | NUMERICAL |
| families $m\sigma$, $mI$ ($r\asymp N$) | $\asymp N^3$ in total | identities (8.7) + NUMERICAL |
| **total $E/(\#\mathcal S_N)^2$** | **9.532** | |

## 9. Numerics (NUMERICAL; evidence, not proof)

**Method.** energy.c enumerates $\mathcal S_N$: for each primitive first row it solves for the second row as an
arithmetic progression. It accumulates $r(M)$ over $M\in[-2N,2N]^4$ in per-thread uint16 arrays, then computes $E$
and class and diagnostic statistics, all in exact integer arithmetic.

**Validation.**
- E agrees with brute.py at N = 5 and 9 (both norms) and N = 7 (sup norm, E = 2,206,548).
- $\sum_M r(M)=(\#\mathcal S_N)^2$ holds in every run.
- The current revision with content diagnostics reproduces E at N = 20, 40, 64, 100, 144.

**Norms.** F means $a^2+b^2+c^2+d^2<N^2$ (strict, as in BK). S means $\max|\text{entry}|\le N$.

**Frobenius (F):**

| N | #S_N | E(S_N) | E/(#S_N)^2 | E/N^4 | D=0 class / N^3 | D=4 class / N^3 |
|---|---|---|---|---|---|---|
| 10 | 580 | 2,435,844 | 7.2409 | 243.6 | 185.8 | 287.5 |
| 20 | 2,356 | 45,261,972 | 8.1542 | 282.9 | 231.3 | 404.6 |
| 28 | 4,756 | 193,276,980 | 8.5447 | 314.4 | 252.3 | 469.3 |
| 40 | 9,460 | 786,888,180 | 8.7929 | 307.4 | 257.4 | 480.3 |
| 56 | 18,676 | 3,147,215,604 | 9.0232 | 320.0 | 270.4 | 505.7 |
| 64 | 24,852 | 5,621,296,980 | 9.1015 | 335.1 | 274.7 | 518.7 |
| 80 | 38,468 | 13,626,417,636 | 9.2084 | 332.7 | 279.5 | 516.9 |
| 100 | 60,260 | 33,797,119,332 | 9.3073 | 338.0 | 282.9 | 517.5 |
| 128 | 98,164 | 90,593,569,044 | 9.4014 | 337.5 | 285.3 | 509.6 |
| 144 | 123,908 | 144,949,598,340 | 9.4410 | 337.1 | 286.1 | 504.3 |
| 160 | 153,604 | 223,520,966,532 | 9.4736 | 341.1 | 286.9 | 501.8 |
| 180 | 194,116 | 358,215,724,356 | 9.5065 | 341.2 | 288.5 | 496.2 |
| 200 | 239,796 | 548,088,523,572 | 9.5316 | 342.6 | 289.2 | 491.0 |

(N = 14, 90, 113 were also run; see runs/.)

**Sup norm (S):**

| N | #S_N | E(S_N) | E/(#S_N)^2 | E/N^4 | D=0 / N^3 | D=4 / N^3 |
|---|---|---|---|---|---|---|
| 20 | 4,084 | 135,414,900 | 8.1189 | 846.3 | 533.8 | 970.2 |
| 40 | 15,668 | 2,106,536,148 | 8.5811 | 822.9 | 566.9 | 1043.4 |
| 80 | 62,900 | 35,337,320,436 | 8.9317 | 862.7 | 597.0 | 1074.3 |
| 100 | 97,396 | 85,432,860,468 | 9.0062 | 854.3 | 601.2 | 1058.3 |
| 128 | 160,692 | 234,621,013,620 | 9.0861 | 874.0 | 609.7 | 1048.4 |
| 160 | 249,780 | 570,319,088,244 | 9.1412 | 870.2 | 612.7 | 1018.9 |

**Growth.**
- Local exponents of E (F): 4.114 (N 40 to 80), 4.036 (80 to 160), 4.019 (100 to 200). Global log-log slopes for
  $N\ge40$: 4.056 (F) and 4.038 (S).
- $E/N^4$ wobbles with the lattice-point error in $\#\mathcal S_N$, so $E/(\#\mathcal S_N)^2$ is the clean statistic.
  Its increments per doubling shrink: 0.639, 0.416, 0.265 (F, from N = 20, 40, 80) and 0.462, 0.351, 0.210 (S).
- Fits over $N\ge40$, by fit.py:

  | norm | fit with $\log N$ (rms) | power fit (rms) | limit implied for $E/N^4$ |
  |---|---|---|---|
  | F | $7.241+0.442\ln N$ ($3.5\cdot10^{-2}$) | $9.896-14.06N^{-0.690}$ ($2.2\cdot10^{-3}$) | about 356 |
  | S | $7.196+0.390\ln N$ ($2.7\cdot10^{-2}$) | $9.432-14.53N^{-0.770}$ ($3.3\cdot10^{-3}$) | about 892 |

  The power fit wins by a factor of more than 10 in rms. This is consistent with the conjecture, with no logarithm.
- The line classes grow like $N^3$ (log-log slopes 3.06 and 3.00 for F; 3.05 and 2.98 for S).

**Distribution (F, N = 200).**
- Of $E/(\#\mathcal S_N)^2 = 9.532$, the generic class is 8.42 (88%); its growth with N accounts for all of the drift.
- The generic $\sum r^2$ is spread over $0.1N\le\|M\|\le1.9N$ and peaks at $\|M\|\approx0.7N$. $\|M\|<0.1N$ carries
  0.8%.
- Counts of generic $M$ with $r\in[2^j,2^{j+1})$, for j = 4..11: 2.24e8, 3.53e7, 5.36e6, 7.26e5, 9.14e4, 9120, 832,
  8. So $\#\{r\ge R\}$ falls like $R^{-2.7}$, steepening to $R^{-3.4}$, faster than the $R^{-2}$ the conjecture
  allows. $M$ with $r\ge512$ carry 0.6-2.4% of E.
- Largest $r$ with $\|M\|\ge N$: 1536 = 7.7N (F, N = 200, $M=144D_0$) and 2168 = 13.6N (S, N = 160, $M=120D_0$).
- Largest $r$ among primitive generic $M$ with $\|M\|\ge N$: 16, 22, 28, 32 at N = 40, 64, 100, 144.

**Reproduce:**

```bash
cd targets/sl2-energy/code
gcc -O3 -march=native -fopenmp -o energy energy.c -lm
./sweep.sh runs && python3 fit.py runs F && python3 fit.py runs S
```

The sweep takes about 15 minutes on 4 cores; N = 200 needs about 4 GB. A single run is `./energy N F|S [threads]`;
the brute-force check is `python3 brute.py N F|S`.

## 10. The main obstacle

- **Decoupling side.** The only known route below the trivial bound is decoupling for the (2,2) cone. Its loss $N^2$
  is attained by configurations inside the cone's 2-planes. The integer points of $\mathrm{SL}_2$ on long unipotent
  lines (the cusp) are exactly such configurations, so (6.9) charges them $N^5$.
  - Excision removes only $N^{2-\kappa}$ points, but their energy must then be bounded some other way.
  - The only uniform per-$M$ input is $r(M)\ll N^{1+\varepsilon}$, which is sharp for special $M$ (8.7). With
    layering this stops at $13/3$.
- **Arithmetic side.** $E=\sum r(M)^2$ is a second moment of lattice-point counts on a 4-parameter family of ternary
  quadric sections.
  - The degenerate (line-carrying) members cost only $N^{3+\varepsilon}$, and the rest have no rational lines.
  - However, pointwise bounds are weak, normalised counts fluctuate along special families, and both the lattice
    (covolume $\|M_0\|$) and the lens region vary with $M$.
  - What is needed is an averaged bound with $N^{\varepsilon}$ loss, i.e. a sharp upper bound for points of height
    $N$ on the 8-dimensional variety $V$. The variables live on $\mathrm{SL}_2$, so the circle method does not apply
    directly, and the spectral formulation needs uniformity up to $\|k\|\sim N^2$.
- **The missing piece.** A way to glue the two: decoupling for the transversal part, arithmetic for the line-rich
  part $X(\kappa)$, with only $N^{\varepsilon}$ loss. Concretely, the "smallest missing lemma" is
  $E(X(\kappa))\ll N^{5-2\kappa-\eta}$ at $\kappa=1/3$ for an improvement, and $\ll N^{4+O(\kappa)}$ for the
  conjecture.

## 11. Is a 40-hour attack plausible? What would be new?

- **Full conjecture:** not plausible in 40 hours. It needs a genuinely new mechanism (Section 10).
- **Improvement for the full set:** plausible, because Section 6 already gives $N^{13/3+\varepsilon}$ as a sketch.
  - A rigorous write-up plus a hostile audit plus a blind reconstruction is a realistic 40-hour deliverable.
  - Novelty is modest (a corollary of BK) and folklore risk is real, but the statement is not in print as far as I
    can find.
  - Going below 13/3 needs one new estimate on the line-rich set, with uncertain prospects.
- **Clean side result:** the cocompact analogue (Section 7).

**Top 3 feasible new-result ideas**
1. **Full-set exponent.**
   - Write up $E(\mathcal S_N)\ll N^{13/3+\varepsilon}$ rigorously, re-deriving (6.23), the spacing claim and (6.9)
     for arbitrary subsets of a shell.
   - Then attack the deep part. Every $A\in X(\kappa)$ has a row or column $(a,b)$ with $|k_1a+k_2b|\le N^{1-\kappa}/|k|$.
     Completing $k$ to $\Delta_k\in\mathrm{SL}_2(\mathbb Z)$ maps $A$ by right multiplication (a linear map, so
     energy-preserving) into $\{g_{11}=y\}$, and each such slice is a union of unipotent lines.
   - Aim for $E(X(1/3))\ll N^{11/3-\eta}$ by bounding cross-energies between slices, using Jing–Wu-type incidence
     bounds inside each 3-dimensional slice. Any $\eta>0$ gives $4+(1-\eta)/3$.
2. **Cocompact analogue.** Prove $E(\Gamma\cap B_N)=N^{4+o(1)}$ for every cocompact arithmetic Fuchsian group:
   quaternion division algebras over $\mathbb Q$, totally real fields via the product embedding, and commensurable
   groups. It is short and likely correct, and it shows that unipotent lines are the only obstruction in BK's
   method. Do a literature check before claiming it.
3. **Structure package for $\mathrm{SL}_2(\mathbb Z)$.**
   - (a) The line classes are $N^{3+o(1)}$ (8.5), correcting the Remark's "around $N^{4}$" for rank-one $M$.
   - (b) Prove the first moment $FM\ll N^{4+\varepsilon}$, using equidistribution of $\mathcal S_N$ mod $q$ for small
     $q$ (spectral gap for congruence subgroups) and the elementary quaternary-quadric count for large $q$.
   - (c) State the conditional theorem "$r(M)\ll N^{\theta+\varepsilon}(1+N/\|M_0\|)\Rightarrow E\ll N^{4+\theta+\varepsilon}$"
     and the level-set equivalence.
   - (d) Record the numerics ($E/(\#\mathcal S_N)^2\to$ about 9.9 for F and 9.4 for S).
   - Low risk, modest value.

**Longer-term route** (SPECULATION, not for 40 hours). A 3-fold analogue of Jing–Wu for the quadric
$\mathrm{SL}_2(\mathbb R)\subset\mathbb R^4$, of the form
$E(X)\ll|X|^{2+\varepsilon}+|X|^{1+\varepsilon}\sum_{\ell:\,|X\cap\ell|\ge2}|X\cap\ell|^2$, would imply the conjecture.
The reason is that $\sum_\ell|\mathcal S_N\cap\ell|^2\ll N^{2+\varepsilon}$ by the count in 8.5. The inequality is
consistent with single lines and with ruled grids, but I have no evidence beyond that.

## 12. Claims in this file, by tag

- **PROVED (published):** BK Theorem 1.32 (excised bound); Oh's decoupling theorem as used by BK.
- **PLAUSIBLE (ours, desk-checked, NOT audited, so not PROVED under PROTOCOL):**
  - the reduction 8.1-8.3;
  - the divisor lemma and the trivial bound $N^{5+\varepsilon}$ (8.4);
  - line classes between $cN^3$ and $N^{3+\varepsilon}$ (8.5);
  - the identities of 8.7;
  - the full-set bounds $N^{9/2+\varepsilon}$ and $N^{13/3+\varepsilon}$ (Section 6);
  - the cocompact analogue (Section 7);
  - the trace-slice corollary of Jing–Wu (Section 5).
- **CONDITIONAL:** pointwise hypothesis plus $FM\ll N^{4+\varepsilon}$ implies $E\ll N^{4+\theta+\varepsilon}$ (8.6).
- **CONJECTURE:** $FM\ll N^{4+\varepsilon}$; the circle-method heuristic for $r(M)$; the 3-fold Jing–Wu-type
  inequality (Section 11).
- **NUMERICAL:** everything in Section 9 and the numerical columns of 8.9.
- **FAILED:** none recorded. Pointwise uniformity $r(M)\ll N^{\varepsilon}$ is false for explicit families (8.7),
  but it was never claimed in print, only expected "generically".
