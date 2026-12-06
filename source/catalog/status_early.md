# status_early.md -- STATUS verification for early-paper problems E1-E3

Checked 2026-12-05 (STATUS role). Scope:
- (E1) J. Bourgain, "On uniformly bounded basis in spaces of holomorphic functions", arXiv:1506.05694.
- (E2) J. Bourgain, M. Lewko, "Sidonicity and variants of Kaczmarz's problem", arXiv:1504.05290.
- (E3) J. Bourgain, J. Kahn, G. Kalai, "Influential coalitions for Boolean Functions", arXiv:1409.3033.

Quote conventions. [TeX] = verbatim from the arXiv TeX source (/agent/work/arxiv/txt/<id>.txt; whitespace
collapsed only). [pdf] = verbatim from a pdftotext extraction of the cited PDF (math symbols transcribed as
extracted; words unchanged). [abs] = verbatim from the arXiv API abstract. Local copies of every preprint cited
below: /agent/work/status_early/. Anything labelled "worker's note" is my own elementary derivation, not a
literature claim; verify before relying on it.

## Summary

| ID | Problem (short) | STATUS | Key citation | Attackability (1-5) |
|---|---|---|---|---|
| E1a | Rudin's problem: uniformly bounded ONB of degree-N homogeneous polynomials on the sphere of C^d, all d | SOLVED | Goncalves-Ferreira-Radziwill arXiv:2610.14160 and Wang-Zhang-Zhu arXiv:2610.29946 (independent, Oct 2026, preprints); d=2 Bourgain PAMS 1985, d=3 Bourgain AJM 2016 | n/a (solved twice) |
| E1b | uniformly bounded ONB of holomorphic polynomials on S_d and on smooth strictly pseudoconvex boundaries | SOLVED | Bourgain, Amer. J. Math. 138 (2016) 571-584, Proposition 2 (same paper) | n/a |
| E2-proportion | Sidon subsystem of size (1-eps)n | STILL OPEN | BL, Ann. Inst. Fourier 67 (2017), Problem 10.1 | 2 |
| E2-2f | 2-, 3-, 4-fold tensor Sidon | SOLVED | Pisier, Math. Res. Lett. 24 (2017) 893-932 (arXiv:1602.02430), Thm 1.1 | n/a |
| E2-Ave | reverse the Rademacher majorization (radMaj) | STILL OPEN | BL Problem 10.3 + "Note added" | 2 |
| E2-Decomp | bounded psi_2 OS = finite union of Sidon systems? | STILL OPEN | Pisier, J. Fourier Anal. Appl. 25 (2019) 995-1007 ("Problem" paragraph); Pisier 2018 (RAFA slides; Li-Queffelec Vol. 2, App. C) | 3 |
| E2-StrongElton | Elton-Pajor with a bounded-size partition | STILL OPEN | BL Problem 10.5 | 2 |
| E2-NoteRS | Rademacher-Sidon implies 2- or 3-fold tensor Sidon? | STILL OPEN | Pisier JFAA 2019: "we cannot decide this for k = 2 or k = 3" | 2 |
| E3-prop4 | largest mean t with no influential (1/2-delta)n coalition | STILL OPEN | BKK, Theory of Computing 20 (2024), art. 4, Question 2.1 | 2 |
| E3-q01 | fixed beta: mean > n^{-beta} yet no 0.1n coalition with Omega(1) influence? | STILL OPEN | BKK ToC 2024, Section 1 | 2 |
| E3-prop5 | half-size coalitions: smallest mean forcing J^+_S >= 1/2 | STILL OPEN | BKK ToC 2024, Question 2.2 | 3 |
| E3-conj | Chor 1989 / Kalai late-80s / Bollobas-Radcliffe (2.4) | SOLVED (all disproved) | BKK Thms 1.1, 1.2; Bollobas-Radcliffe, JCTA 72 (1995) | n/a |

---

## E1. Bourgain, arXiv:1506.05694 (v1 2015-06-18) = Amer. J. Math. 138 (2016), no. 2, 571-584

Bourgain takes both problems from Shiffman, arXiv:1404.1508: "In the introductory part of \cite {S}, the
following two problems are put forward." [TeX]. Problem 1 is Rudin's problem (GFR 2026 call it "Rudin's problem"
and say it was proposed by Rudin at a 1983 Princeton conference).

- Problem 1 [TeX]: "Let $B_d$ be the closed unit ball in $\mathbb C^d$ and $S_d=\partial B_d=\{\zeta \in
  \mathbb C^d$; $\Vert \zeta\Vert =\langle \zeta, \zeta\rangle^{\frac 12} =1\}$ the unit sphere. Denote for
  $N=1, 2, 3\ldots$ $$ \mathcal P_N=\mathcal P_N^{(d)}= \text{ span} \{\zeta^\alpha
  =\zeta_1^{\alpha_1}\cdots\zeta_d^{\alpha_d}; \alpha_i\geq 0 \text { and } |\alpha|=\alpha_1+\cdots+
  \alpha_d=N\}\eqno{(1.1)} $$ the space of degree $N$ homogenous polynomials. Do the spaces $\mathcal P_N$ have
  orthonormal basis that are uniformly bounded in $L^\infty (B_d)$?"
- Problem 2 [TeX]: "Does the Hilbert space of homomorphic polynomials on $S_d$ admit a uniformly bounded
  orthonormal basis? Same question for smooth strictly pseudo-convex domain $\Omega \subset\mathbb C^d$."

### E1a  Rudin's problem (uniformly bounded ONB of P_N^{(d)}, all d)  -- STATUS: SOLVED
- Evidence:
  - d = 2: J. Bourgain, "Applications of the spaces of homogeneous polynomials to some problems on the ball
    algebra", Proc. Amer. Math. Soc. 93 (1985), no. 2, 277-283 (ref. [B] of arXiv:1506.05694).
  - d = 3: Bourgain, arXiv:1506.05694 = Amer. J. Math. 138 (2016) 571-584, Proposition 3 [TeX]: "The spaces
    $\mathcal P_N^{(3)} =\text {\rm span}[\zeta_1^{j_1} \zeta_2^{j_2}\zeta_3^{N-j_1-j_2}; j_1, j_2\geq 0, j_1
    +j_2\leq N]$ admit uniformly bounded basis."
  - all d >= 2: F. Goncalves, J. P. Ferreira, M. Radziwill, "Uniformly Bounded Orthonormal Bases of Homogeneous
    Polynomials on the Complex Sphere", arXiv:2610.14160 (v1 2026-10-09, v2 2026-11-01, math.CA), Theorem 1.
    Abstract [pdf]: "We resolve the long-standing problem of Rudin concerning uniformly bounded orthonormal
    bases of homogeneous polynomials on complex unit spheres. Specifically, we show that for every K ≥ 2 and
    N ≥ 0 there exists a basis of degree N homogeneous polynomials in C^K that is orthonormal with respect to
    the surface measure of the unit sphere of C^K and uniformly bounded by a constant depending only on K on
    the unit ball of C^K. Bourgain resolved the case K = 2 in 1985 and the case K = 3 in 2016. No cases K ≥ 4
    were previously known." The authors report a Lean formalization (linked from the paper).
  - all d >= 2, independently: P. Wang, F. Zhang, Z. Zhu, "Rudin's Problem on Uniformly Bounded Homogeneous
    Orthonormal Bases", arXiv:2610.29946 (2026-10-21, math.FA), Theorem 1.1 / Corollary 1.2, with explicit
    bound ||p_{N,j}||_inf <= exp(d log d / 2 + O(d)). Abstract [abs]: "For $d=2$ and $d=3$ the answer is due to
    Bourgain, but the general-dimensional case has remained open. This paper gives an affirmative answer to
    Rudin's problem in every fixed dimension." On independence [pdf]: "After comparing our work with that of
    Gonçalves, Ferreira and Radziwill, we find that our approach and basis construction differ from theirs."
  - GFR's generative-AI statement also mentions an independent construction by M. Lewko registered the same day
    as GFR v1. I found no public Lewko preprint on this (arXiv author listing for Lewko, checked 2026-12-05).
  - Caveat: both proofs are recent preprints (not yet refereed). Two independent methods (below) make the
    result very likely correct.
- What was known for d >= 4 before Oct 2026: B. Shiffman, arXiv:1404.1508 (uniformly bounded orthonormal systems
  in P_N of cardinality >= beta_d dim P_N); J. Marzo, J. Ortega-Cerda, Bull. LMS 47 (2015) 883-891 (cardinality
  (1-eps) dim P_N). GFR [pdf]: "Neither result gives a complete basis."
- Searches done: Semantic Scholar citation list of arXiv:1506.05694 (2 citing records, one is 2610.14160);
  arXiv API abstract search abs:"uniformly bounded" AND abs:"homogeneous polynomials", newest first (found
  2610.29946 and 2610.14160); arXiv author listing au:Lewko (2025-2026); web searches (exact strings not all
  logged) on Rudin's problem and uniformly bounded orthonormal bases of homogeneous polynomials on the ball/sphere.
  Read in full: 2610.14160 v2. Read intro, construction outline and AI/independence statements: 2610.29946.
- Most recent source confirming openness: n/a (solved). Last statements of openness: GFR abstract (Oct 2026)
  "No cases K ≥ 4 were previously known."; WZZ abstract (Oct 2026), quoted above.

### E1b  Bounded ONB of holomorphic polynomials on S_d / on boundaries of smooth strictly pseudoconvex domains  -- STATUS: SOLVED
- Evidence: solved by Bourgain in the same paper, Proposition 2 [TeX]: "If $\Omega \subset \mathbb C^d$ is a
  smooth strictly pseudo-convex domain, then the holomorphic polynomials on $\partial\Omega$ admit a uniformly
  bounded orthonormal basis." [TeX]: "On the other hand, one can provide an affirmative solution to Problem 2,
  without going through Problem 1." Proof: the Ovsepian-Pelczynski criterion (E has a bounded ONB iff E ∩ L^inf
  is dense in E and the unit ball of E ∩ L^inf is not totally bounded in L^2), with non-total-boundedness from
  Ryll-Wojtaszczyk/Kashin polynomials (ball) or Low's inner-function-type theorem plus Henkin-Kerzman-Lieb
  polynomial approximation (general Omega). GFR (2026) also note the Olevskii/Ovsepian-Pelczynski +
  Ryll-Wojtaszczyk route to a polynomial (non-homogeneous) bounded ONB of H^2(B_K), and Rudin's non-polynomial
  construction via the Aleksandrov/Low inner functions.
- Searches done: same as E1a.
- Most recent source confirming openness: n/a (solved in 2015/2016 by Bourgain).

### E1 methods: what the d=2 and d=3 constructions use, Bourgain's stated obstacle, and how d>=4 was done

d = 2 (Bourgain 1985; recalled in arXiv:1506.05694 Section 3, eqs. (3.1)-(3.3)).
- Basis: phi_k(z,w) = (N+1)^{-1/2} sum_{j=0}^N sigma_j e(jk/(N+1)) z^j w^{N-j}/||z^j w^{N-j}||_2,
  k = 0..N. That is, the normalized monomials are multiplied by a unimodular sequence sigma_j, then an (N+1)-point
  DFT is applied. Orthonormality is just unitarity of the DFT.
- Boundedness: on |z|^2 = t, the weights sqrt(N+1) * (binom(N,j) t^j (1-t)^{N-j})^{1/2} have size
  (N t(1-t))^{-1/4} sqrt(N+1) on a window |j - Nt| <~ sqrt(N t(1-t)) (Stirling) and decay exponentially outside
  it. Summation by parts then reduces everything to the one property used [TeX]: "the only relevant property
  of $\{\sigma_j\}$ is bound $$ \max_\theta \Big|\sum_{j\in I}\sigma_j e(j\theta)\Big|\leq
  C|I|^{\frac 12}\eqno{(3.3)} $$ where $I\subset\mathbb Z$ is an arbitrary interval".
- sigma_j = Rudin-Shapiro signs. GFR [pdf]: "Consequently, Bourgain’s K = 2 construction works equally well
  with the choice σ_j = e(√2 j^2)." (by Hardy-Littlewood quadratic Weyl sums for bounded partial quotients).
- Tools (basis as recalled by Bourgain in 2016; the 1985 paper itself was not re-read): Rudin-Shapiro (or
  quadratic-phase) square-root cancellation, DFT, Stirling. Not used in this basis: Ryll-Wojtaszczyk polynomials,
  Kerzman-Stein, finite fields.

d = 3 (Bourgain 2016, Proposition 3; N odd).
- Index triangle Delta = {(j1,j2): j1,j2 >= 0, j1+j2 <= N} = Delta0 ∪ Delta' ∪ Delta'', where Delta0 = {j1 = 0},
  Delta' = {j1 >= 1, j2 <= (N-1)/2}, Delta'' = {j1 >= 1, j2 >= (N+1)/2}. Orthogonal splitting P_N = X ⊕ Y,
  where Y is spanned by the j1 = 0 monomials.
- Y: reuse the d=2 basis, psi_k = (N/2+1)^{1/2} phi_k (3.6). It is orthonormal in L^2(S_3) but only
  ||psi_k||_inf <~ N^{1/2} (3.7).
- X, cut-and-paste: an affine lattice map T moves the triangle Delta'' so that, as lattice point sets,
  Delta' ∪ T(Delta'') = {1..N} x {0..(N-1)/2} (3.11). The basis eta_j is the 2-D DFT on this box, evaluated at
  k (k in Delta') or Tk (k in Delta''), times a unimodular multiplier u_k ((3.12)-(3.13)). Orthonormality is
  unitarity of the 2-D DFT.
- Multiplier: u_k = e(sqrt2 (k1^2 + k2^2)) (3.14). [TeX]: "This is the main novel input compared with \cite{B}
  (Rudin-Shapiro sequence based constructions do not seem to fit our purpose)." and "The only role of $\sqrt 2$
  is its diophantine property" (3.15): min_{x != 0} |x| ||x sqrt2|| > c.
- Lemma 4: mollified 2-D quadratic sums over boxes, and over sheared boxes in the variables (k1+k2, k1) used
  near the hypotenuse, are <~ sqrt(M1 M2) uniformly in the linear phase. Proof: square, substitute
  (k-k', k+k'), apply Poisson summation in one variable, then count l with ||sqrt2 l|| ~ 2^{-s} via (3.15).
- Localization: Stirling on the trinomial weights ((3.23)-(3.25)) concentrates them on tiles
  |k1 - t1 N| <~ sqrt(t1 N), |k2 - t2 N| <~ sqrt(t2 N) (3.26)-(3.27), or on sheared tiles (3.28) when j3 is
  small, with Gaussian decay. On each tile ∩ Delta' and tile ∩ Delta'' the DFT phase is affine, so Lemma 4
  gives O(1). Summing the tiles gives ||eta_j||_inf = O(1).
- Olevskii absorption: the N+1 bad functions psi_k are mixed with the good eta_j by an orthogonal D x D matrix
  built from the discrete Haar system H^(m), 2^m <= D < 2^{m+1}, D = (N+1)(N+2)/2 ((3.8)-(3.10)). The result
  satisfies ||g_k||_inf <= C N/sqrt(D) + C = O(1).
- Tools: DFT on a box plus one lattice-preserving cut-and-paste; quadratic phase with Diophantine sqrt2 and
  Poisson summation; Stirling localization; Olevskii-Haar absorption. Ryll-Wojtaszczyk/Kashin,
  Ovsepian-Pelczynski and Henkin-Kerzman-Lieb enter only Problem 2 (Prop. 2). No Kerzman-Stein; no finite
  fields.

Bourgain's stated obstacle for d >= 4. He gives no precise obstruction, only [TeX]: "Extending the approach from
\cite {B} to $d>2$ turns out to be not straightforward. In this paper we will give an construction for $d=3$
which potentially may be generalized to higher dimension, though this could require additional work." and
"We believe that (unlike \cite{B}) this approach may be generalizable and will indicate how." The promised
indication does not appear: the section ends with the tiling sketch and "This completes the proof of
Proposition 3." GFR (2026) name the actual difficulties [pdf]: "Compared to Bourgain’s construction one
complication that emerges in higher dimension is that we will need a multi-variable analogue of (1) over an
arbitrary polytope. The analogue of the “cut-and-paste” construction (needed for orthogonality) increases in
complexity and we can no longer map j_1 + · · · + j_K ≤ N directly to a simple rectangular region, which makes
the relevant exponential sum estimates harder."

How the 2026 proofs handle d >= 4.
- GFR (arXiv:2610.14160):
  - Basis phi_l(z) = sum_{|j|=N} binom(N,j)^{1/2} z^j e(alpha sum_s j_s^2 + U_N(j_1..j_k) . D_N l), with alpha
    of bounded partial quotients and D_N = diag(1/(N/k+1), ..., 1/(N+1)).
  - U_N is an Aff_k(Z)-equidecomposition of the simplex S_N onto the box B_N = prod_{s=1}^k [0, N/(k+1-s)]
    with bounded complexity (Prop. 4; needs lcm(1..k) | N; built from unimodular triangulations and equal
    Ehrhart polynomials, plus an explicit recursive construction).
  - Theorem 2: square-root cancellation sup_theta |sum over (Z-polytope ∩ box I) of e(alpha sum c_j n_j^2 +
    theta.n)| << vol(I)^{1/2}, with a sectional bound on hyperplanes. Proved for balanced boxes (Thm 14) and
    reduced to them by a decomposition theorem for unbalanced boxes (Thm 21, Lenstra-like).
  - Faces (Lemma 11) and absorption (Lemma 12) as in Bourgain; induction on K removes the divisibility
    condition.
- WZZ (arXiv:2610.29946), no rearrangement and no absorption at all [pdf]: "Our construction works directly on
  the simplex of multi-indices. For d ≥ 2, we multiply the normalized monomials by a quadratic phase and combine
  them using the (d − 1) × (d − 1) minors of the normalized discrete Fourier matrix of order N + d − 1. The
  Cauchy–Binet formula shows that these polynomials form an orthonormal basis. The same formula works for every
  degree N and requires neither a piecewise rearrangement of the simplex nor an absorption argument."
  - Stars and bars: the simplex is in bijection with the (d-1)-subsets of [N+d-1], and the (d-1)-th exterior
    power of a unitary matrix is unitary.
  - Each basis element is a combination of (d-1)! coordinate rotations of the single polynomial
    F_{N,d}(z) = sum_{|alpha|=N} e(sqrt2 sum_k alpha_k^2) (N!/alpha!)^{1/2} z^alpha.
  - ||F_{N,d}||_inf <= A^d d^{1/4}, via a factorization into Poisson weights and a weighted quadratic
    exponential-sum bound.
  - The result extends to unitarily invariant RKHS on B_d iff sup_m a_m/D_{m,d} < infinity.

Related open questions surfaced here (not Bourgain's Problems 1-2; see Side leads): the real-sphere analogue
(GFR [pdf]: "In this setting the problem is open for any M ≥ 2."), and Bourgain's points/lines question.

---

## E2. Bourgain-Lewko, arXiv:1504.05290 (v3) = Ann. Inst. Fourier (Grenoble) 67 (2017) 1321-1352, DOI 10.5802/aif.3111

Received 4 June 2015, revised 15 July 2016, accepted 15 Sept 2016. Published numbering: Problem 10.1
(= pro:proportion), 10.2 (pro:2f), 10.3 (pro:Ave), 10.4 (pro:Decomp), 10.5 (pro:StrongElton). The "Note added"
is retained in the published version. Terminology: BL's "Rademacher-Sidon" = Pisier's "randomly Sidon". BL's
"k-fold tensor" is the diagonal system Phi_j = phi_j ⊗ ... ⊗ phi_j ([TeX], Theorem thm:tensor).

Reference inequality (radMaj) [TeX]: "Let $\phi_1,\phi_2,\ldots,\phi_n$ be a $\psi_2(C)$ system, uniformly
bounded by $M$ and let $x_1,x_2,\ldots,x_n$ be vectors in a normed space $X$. Then \begin{equation}
\label{eq:radMaj} \int || \sum_{j=1}^{n} \phi_j(\omega) x_j || d\omega \lesssim C M \int || \sum_{j=1}^{n}
r_j(\omega) x_j || d\omega. \end{equation}"

### E2-proportion  Sidon subsystem of size (1-eps)n (Problem 10.1)  -- STATUS: STILL OPEN
- Quote [TeX]: "Does there exists a constant $\gamma := \gamma(M,C,\epsilon)$ such that for any OS of size $n$,
  uniformly bounded by $M$, and satisfying the $\psi_2(C)$ condition, there exists a subset $A \subseteq [n]$
  with $|A| \geq (1-\epsilon) n$ such that $$|| \sum_{j \in A} a_j \phi_j ||_{L^{\infty}} \geq \gamma \sum_{j
  \in A}|a_j|?$$"
- Evidence: no solution found. Known:
  - BL Theorem thm:proportional gives a Sidon subset of size alpha(C,M) n, with alpha small (Elton-Pajor).
  - Worker's note: Pisier's martingale example (JFAA 2019, Theorem 1: f_n = eps_n 1_{A_{n-1}}, ||S_n||_inf <=
    1 + c_eps sqrt(n-1), ||f_n||_2 >= (1+eps)^{-1}, ||phi_n||_inf <= 1+eps) forces
    gamma(eps) <~ eps/(1-eps): take a_j = ||f_j||_2 on A, so the sum is S_n minus at most eps n terms.
  - So any positive answer must have gamma -> 0 as eps -> 0. The example is not a counterexample.
- What remains: the whole problem (either direction).
- Searches done: Semantic Scholar citation lists of arXiv:1504.05290 (21 records), 1602.02430 (16),
  1607.01053 (24), 1705.08680 (0), 1704.02969 (1 = 1602.02430); arXiv author listing au:Lewko (2025-2026: 2604.27501,
  2605.19310, 2606.06669, 2606.22882, 2609.18491, 2609.27023, 2611.34837); web searches (topics; exact strings
  not all logged) on: BL open problems, "(1-eps)n" / proportional Sidon subsystem of subgaussian bounded OS,
  Kaczmarz Scottish Book Problem 130 + MathOverflow, Sidon decomposition of subgaussian systems, tensor
  Sidon k=2,3, reversed Rademacher majorization. Read: Pisier MRL 2017, JFAA 2019, survey arXiv:1607.01053,
  Monatsh. 2018 (arXiv:1705.08680), arXiv:1607.05674, RAFA 2018 slides, Li-Queffelec Vol. 2 (2018) App. C,
  Lewko arXiv:2606.06669; abstracts of Dodos-Tyros PAMS 2020 (arXiv:1902.05297), Song arXiv:2602.22342,
  Limonova-Malykhin-Temlyakov arXiv:2402.00848 (none addresses 10.1).
- Most recent source confirming openness: no later paper restates 10.1. The latest statement is the published
  BL paper itself (AIF 67 (2017), Section 10, Problem 10.1). Pisier's 2019 "Problem" paragraph (quoted under
  E2-Decomp) recalls only the proportional (theta n) theorem.

### E2-2f  Two-, three- or four-fold tensor Sidon (Problem 10.2)  -- STATUS: SOLVED
- Quote [TeX]: "Is the two, three, or four-fold tensor of a uniformly bounded $\psi_2(C)$ orthonormal system
  Sidon?"
- Evidence: G. Pisier, "On uniformly bounded orthonormal Sidon systems", Math. Res. Lett. 24 (2017) 893-932,
  arXiv:1602.02430, Theorem 1.1. Abstract [pdf]: "In answer to a question raised recently by Bourgain and
  Lewko, we show, that any uniformly bounded subGaussian orthonormal system is ⊗2 -Sidon." BL "Note added"
  [TeX]: "G. Pisier has recently proven that the two-fold tensor of a $\psi_2(C)$ orthonormal system is Sidon
  providing an affirmative solution to Problem \ref{pro:2f}."
- Worker's note: ⊗2 implies ⊗3 and ⊗4. If ⊗k is Sidon with constant gamma and ||phi_n||_inf <= M, then
  ||sum a_n phi_n^{⊗(k+1)}||_inf >= sup_y gamma sum |a_n||phi_n(y)| >= gamma sum |a_n| ||phi_n||_1 >=
  (gamma/M) sum |a_n|, using ||phi_n||_1 >= ||phi_n||_2^2/||phi_n||_inf.
- Most recent source confirming openness: n/a (solved 2016).

### E2-Ave  Are all orthonormal psi_2(C) averages equivalent / can (radMaj) be reversed? (Problem 10.3)  -- STATUS: STILL OPEN
- Quote [TeX]: "Are all orthonormal $\psi_2(C)$ averages equivalent? In other words, if
  $\phi_1,\phi_2,\ldots,\phi_n$ are uniformly bounded, orthonormal and $\psi_2(C)$ can the inequality
  \eqref{eq:radMaj} be reversed?"
- Evidence: no solution found.
  - BL "Note added" [TeX]: "This raises the problem of deciding if Rademacher-Sidonicty implies that the three
    or two-fold tensor is Sidon. This would follow from an affirmative answer to Problem \ref{pro:Ave}."
  - Since Pisier (JFAA 2019) still "cannot decide" k = 2, 3 (E2-NoteRS), no affirmative answer to 10.3 was
    known in 2019.
  - Possibly related: S. V. Astashkin, "On comparing systems of random variables with the Rademacher
    sequence", Izv. Math. 81 (2017), no. 6, 1063-1079, DOI 10.1070/IM8468. The zbMATH review 1391.46018
    (V. Kadets) says that tail-majorization by Rademacher transfers from scalar to vector coefficients, and
    that the reverse transfer "is in general not valid, which is demonstrated by means of a concrete example of
    a sequence \((f_n)\)".
  - That result concerns distributional (tail) majorization for general sequences. Whether the example is a
    uniformly bounded orthonormal psi_2 system violating the averaged reverse inequality is UNVERIFIED (full
    text not accessible; mathnet.ru fetches timed out).
- What remains: the whole problem.
- Searches done: as for E2-proportion, plus zbMATH (Astashkin 2017) and attempted mathnet.ru full text.
- Most recent source confirming openness: BL, AIF 67 (2017), Problem 10.3 + "Note added" (quoted). Indirect:
  Pisier JFAA 25 (2019), quoted under E2-NoteRS.

### E2-Decomp  Is a uniformly bounded psi_2(C) OS a finite union of Sidon systems? (Problem 10.4)  -- STATUS: STILL OPEN
- Quote [TeX]: "Is a uniformly bounded $\psi_2(C)$ OS a finite union of Sidon systems?"
- Evidence: no solution found. Relations:
  - Worker's note: an affirmative E2-StrongElton implies an affirmative E2-Decomp. BL Thm thm:RS gives
    E||sum r_j a_j phi_j||_inf >= gamma~(C) sum |a_j|. Apply 10.5 in X = L^inf to x_j = phi_j/||phi_j||_inf
    (unit vectors, ||phi_j||_inf in [1,M]); the hypothesis holds with gamma~/M, and each part of the partition
    is Sidon with constant M/beta.
  - For characters the analogue (Pisier's conjecture: Sidon / subgaussian sets are finite unions of
    quasi-independent sets) is open over Z. It is now proved for bounded-torsion groups by Lewko (2026; Side
    leads), which is a different statement.
- What remains: the whole problem. Pisier suggests a negative answer and a route to it (quoted below).
- Searches done: as for E2-proportion. One web-search summary claimed Pisier had answered 10.4 negatively; I
  rejected it after reading Pisier, who says the opposite (quote below).
- Most recent sources confirming openness:
  - G. Pisier, "A note on Sidon sets in bounded orthonormal systems", J. Fourier Anal. Appl. 25 (2019) 995-1007,
    arXiv:1704.02969 [pdf]: "Problem : In [2] Bourgain and Lewko show that any n-tuple forming a β-subgaussian
    orthonormal system uniformly bounded by a constant C contains a subset of cardinality ≥ θn with θ = θ(β, C)
    > 0 that is Sidon with Sidon constant at most f (β, C). They ask whether any such system is actually the
    union of k(β, C) Sidon sequences with Sidon constant at most f (β, C). Is this true for uniformly bounded
    martingale difference sequences normalized in L2 ? Although for the example appearing in the proof of
    Theorem 1 the answer is affirmative (consider e.g. a partition into odd and even k’s), we believe that a
    more involved one with values in {−1, 0, 1} as in (4) but with a more subtle choice of the predictable sets
    An−1 , should yield a counterexample." (Only the "ﬀ"/"ﬃ" ligatures of the extraction were normalized.)
  - G. Pisier, RAFA 2018 slides (https://www.math.kent.edu/~zvavitch/RAFA2018/info_about_talks_files/Pisier.pdf)
    [pdf]: "Open Question: Are subGaussian systems finite unions of Sidon systems ?"
  - D. Li, H. Queffelec, Introduction to Banach Spaces: Analysis and Probability, Vol. 2 (2018), Appendix C
    (by G. Pisier), p. 309 [pdf]: "Among the many interesting open questions raised by Bourgain and Lewko in
    [2], we should mention this one: is any sub-Gaussian uniformly bounded orthonormal system the union of
    finitely many Sidon systems?"
  - No 2019-2026 resolution found.

### E2-StrongElton  Partition version of Elton-Pajor (Problem 10.5)  -- STATUS: STILL OPEN
- Quote [TeX]: "Let $x_1,x_2,\ldots,x_n$ be a set of unit vectors in a Banach space $X$. Assume that $$ \gamma
  \sum_{i=1}^{n}|\lambda_i| \leq \int \left|\left| \sum_{i=1}^{n} \lambda_i r_i(\omega) x_i
  \right|\right|d\omega $$ for all scalar sequences $\{\lambda_i\}$ and $\gamma>0$. Does there exists a
  $M:=M(\gamma)$ and $\beta:=\beta(\gamma)>0$ such that $\{1,2,\ldots,n\}$ may be partitioned into $M$ sets
  $\{A_j\}_{j=1}^M$ such that $$\beta \sum_{i \in A_j}|\lambda_i| \leq \left|\left| \sum_{i\in A_j} \lambda_i
  x_i \right|\right|?$$"
- Evidence: no solution found. Remarks:
  - The hypothesis is hereditary, and Elton-Pajor gives an l1-subset of proportion c(gamma) in every subset.
    Greedy extraction therefore gives O(log n) pieces; the question asks for O(1) pieces.
  - This is a Banach-space analogue of the Rado-Horn decomposition, the same mechanism behind the
    bounded-torsion Sidon decomposition (Malliavin(-Brameret), Bourgain, Lewko 2026).
  - An affirmative answer implies E2-Decomp (see there). For characters in C(G) the statement is trivially true
    by Rider's theorem, so the content is for general Banach spaces / general bounded OS.
- Searches done: as for E2-proportion (plus Elton-Pajor / Rado-Horn keywords in the web searches).
- Most recent source confirming openness: no later restatement found; latest is BL, AIF 67 (2017), Problem 10.5.

### E2-NoteRS  Rademacher-Sidon implies 2- or 3-fold tensor Sidon? (from BL "Note added")  -- STATUS: STILL OPEN
- Quote (BL "Note added") [TeX]: "In addition, Pisier has shown that that weaker hypothesis of
  Rademacher-Sidonicty implies that the four-fold tensor is Sidon. This raises the problem of deciding if
  Rademacher-Sidonicty implies that the three or two-fold tensor is Sidon. This would follow from an affirmative
  answer to Problem \ref{pro:Ave}."
- Evidence: Pisier MRL 2017, Theorem 2.7: randomly Sidon iff ⊗4-Sidon iff ⊗k-Sidon for k >= 4. ⊗1 is false
  (BL's example). k = 2, 3 are unresolved.
- Searches done: as for E2-proportion.
- Most recent sources confirming openness:
  - Pisier JFAA 25 (2019), arXiv:1704.02969 [pdf]: "Naturally, this last result raises the question whether ⊗4
    -Sidon can be replaced by ⊗k -Sidon for k < 4. While we cannot decide this for k = 2 or k = 3, the goal of
    the present note is to settle the question at least for k = 1."
  - Pisier, RAFA 2018 slides [pdf]: "Open question: What about k = 2 or k = 3 ?"
  - Pisier survey "Subgaussian sequences in probability and Fourier analysis" (arXiv:1607.01053), Remark 10.5
    [pdf]: "Here, the cases k = 2 and k = 3 remain open."
  - Pisier MRL 2017, Remark 2.8 [pdf]: "We do not know whether, in the situation of Theorem 2.7, ⊗4 -Sidon
    already implies ⊗2 -Sidon. By [5], it does not imply Sidon."

---

## E3. Bourgain-Kahn-Kalai, arXiv:1409.3033 (v1 2014-09-10); published as "Influential Coalitions for Boolean Functions I: Constructions", Theory of Computing 20 (2024), article 4, pp. 1-13, DOI 10.4086/toc.2024.v020a004

Received Feb 16, 2013; revised Oct 12, 2020; published Sept 30, 2024 (special issue "Analysis of Boolean
Functions").
- ToC version [pdf]: "In the subsequent part II, we improve the preceding consequence of KKL." and "(The results
  and proofs of both parts were given together in the arXiv publication [6].)" No Part II found as of
  2026-12-05.
- Earlier note: J. Kahn, G. Kalai, "Functions without influential coalitions", arXiv:1308.2794 (2013). Its
  Question 2.6 is the same as prop4.
- Numbering: arXiv labels prop4/prop5 = arXiv Questions 2.6/2.7 = ToC Questions 2.1/2.2.
- Notation: J^+_S(f) = I^+_S(f) + E f = Pr[a uniform setting of the variables outside S does not force f = 0].
  Trace form: J^+_S(f) = 2^{-|T|} |F|_T| with F = f^{-1}(1) and T = [n] \ S. J^+_S is monotone increasing in S.

### E3-prop4  Largest t with E f = t and no (1/2-delta)n-coalition of influence alpha toward 1  -- STATUS: STILL OPEN
- Quote (arXiv, label prop4) [TeX]: "For fixed $\alpha,\delta >0$, what is the largest $t\in (0,1/2)$ for which
  one can find Boolean functions $f$ with $\mathbb E f=t$ and $I^+_S(f)<\ga$ for every $S\sub [n]$ of size
  $(1/2-\gd)n$?" followed by "As far as we know $t> n^{-\gb}$ (with $\gb$ depending on $\ga,\gd$) is possible."
  The ToC 2024 Question 2.1 [pdf] has the same text with "of size at most (1/2 − δ)n".
- Evidence (known bounds; no later progress found). Write t*(alpha, delta).
  - Lower bound: BKK Thm 1.2 (arXiv prop2) gives E f > (1-eps)^n with J^+_S <= exp(-n^a) for all |S| =
    (1/2-delta)n, and by their remark [TeX] "This can be strengthened a bit to require $\mathbb E f >
    \exp[-n^{1-c}]$ for some fixed $c=c_\gd>0$." So t* >= exp(-n^{1-c_delta}).
  - Upper bound: the KKL consequence, BKK Thm 2.4 (arXiv t:ra2) [TeX]: "For every $\delta, \epsilon >0$, there
    is an $\ga>0$ such that for large enough $n$ and any $f$ with $\mathbb E f\geq n^{-\ga}$, there is an
    $S\sub [n]$ with $|S|=\delta n$ and $$J^+_S(f) \ge 1-\epsilon.$$" With delta' = 1/2 - delta this gives
    t* <= n^{-beta(alpha,delta)} (for alpha < 1/2).
  - BKK Thm 1.3 (arXiv prop3; proof in the arXiv version, "part II" in ToC): for each C there is delta(C) > 0
    such that E f > n^{-C} gives an S with |S| <= (1/2 - delta)n and J^+_S > .9. This only helps when
    delta < delta(C).
  - Gap: exp(-n^{1-c}) <= t* <= n^{-beta}. BKK [TeX]: "Note that the gap between Theorems \ref{prop2} and \ref
    {prop3} is substantial and our modest progress is likely not the final word on the problem."
  - Commented-out line in the arXiv TeX source (NOT in the compiled paper or the ToC version), placed after
    prop5: "%; but we guess the truth is $t=\exp[-\Theta{(\log^cn})]$, for some $c>1$, perhaps $c=2$." It is
    followed by a co-author's comment questioning the guess. Treat it as an informal hint only.
- What remains: determine t*(alpha, delta) up to the exponent scale: polynomial, quasi-polynomial, or
  exp(-n^c). Any improvement of either bound for fixed delta would be new.
- Searches done:
  - Semantic Scholar: citation list of arXiv:1409.3033 (2 records: Cohen-Haitner-Makriyannis-Orland-Samorodnitsky
    arXiv:1907.11329, J. Cryptology 2022; Kopparty-Sha arXiv:2410.22040). Record of DOI
    10.4086/toc.2024.v020a004 (0 citations).
  - arXiv API: abs:"influential coalitions" OR abs:"large coalitions" OR ti:coalitions AND cat:math.CO (57
    hits, newest first, read through 2026-11); abs:"coalition" AND abs:"Boolean function" (newest first).
  - Web searches: "\"influential coalitions\" Boolean functions Bourgain Kahn Kalai question coalition half the
    variables influence toward one"; "Gil Kalai blog \"influential coalitions\" Chor conjecture disproved
    Bourgain Kahn"; "\"Influential coalitions for Boolean functions II\" Bourgain Kahn Kalai"; "traces of
    families \"defect Sauer\" OR \"Sauer-Shelah\" trace on half of the coordinates large fraction Bollobas
    Radcliffe Piga Schulke 2021 2023 2025".
  - Read: Kahn-Kalai arXiv:1308.2794; Kalai's blog post "Nati's influence" (2008, Feb 2013 update: both
    conjectures disproved); ToC 2024 version; Alon-Moshkovitz-Solomon arXiv:1804.10717 (polynomial-size
    families only: Tr(n, n^r, alpha n)); Kopparty-Sha arXiv:2410.22040 (cites BKK only for Thm 1.1);
    arXiv:1907.11329 (a different combinatorial conjecture); Piga-Schulke JCTA 2021 and arXiv:2406.18870
    (traces on n-1 coordinates); Przybylowski arXiv:2404.00084 (SIDMA 39 (2025), joint influence of d-sets);
    Ivanov-Viola arXiv:2406.19467 (resilient functions, coalitions cn/log^2 n); Chattopadhyay-Gurumukhani
    arXiv:2609.16401 and Friedgut arXiv:2610.03086 (sublinear coalitions on [0,1]^n / large alphabets).
  - None addresses Questions 2.1/2.2.
- Most recent source confirming openness: BKK, Theory of Computing 20 (2024), art. 4, Section 2, "Two problems",
  Question 2.1 [pdf]: "For fixed 𝛼, 𝛿 > 0, what is the largest 𝑡 ∈ (0, 1/2) for which one can find Boolean
  functions 𝑓 with 𝜇(𝑓) = 𝑡 and 𝐼+𝑆(𝑓) < 𝛼 for every 𝑆 ⊆ [𝑛] of size at most (1/2 − 𝛿)𝑛? As far as we know
  𝑡 > 𝑛−𝛽 (with 𝛽 depending on 𝛼, 𝛿) is possible." (revised 2020, published Sept 2024).

### E3-q01  Fixed beta: E f > n^{-beta} but no 0.1n-coalition with Omega(1) influence?  -- STATUS: STILL OPEN
- Quote [TeX]: "For example, could it be that there is some fixed $\gb$ such that there are $f$'s with $\mathbb
  E f> n^{-\gb}$ for which no $S$ of size $0.1 n$ has influence $\gO(1)$?" Same sentence in ToC 2024, Section 1.
- Evidence: this is the polynomial-versus-superpolynomial dichotomy of E3-prop4 at delta = 0.4. A "yes" means
  t*(alpha, 0.4) >= n^{-beta}. A "no" means the exponent in Thm 2.4 can be taken arbitrarily large at coalition
  size 0.1n, which is what Thm 1.3 achieves only for sizes (1/2 - delta(C))n.
- Searches done / most recent source: as for E3-prop4 (ToC 2024 restates it verbatim; no later work found).

### E3-prop5  Coalitions of exactly half the variables  -- STATUS: STILL OPEN
- Quote (arXiv, label prop5) [TeX]: "Given $\mathbb E f \ll 1$ what can be said about the maximum of
  $J_S^+(f)$ for $|S|=n/2$? What is the smallest $t$ such that for each $f$ with $\mathbb E f=t$ there is some
  $S$ of size $n/2$ with $J_S^+(f) \ge 1/2 ?$"
- Evidence: no later work found. Context (BKK): if |F| > sum_{i<n/2} binom(n,i), i.e. E f > 1/2 - Theta(n^{-1/2}),
  Sauer-Shelah gives an S of size n/2 with J^+_S = 1.
- Worker's notes (elementary, not stated in BKK). Let t*_half be the threshold; it is well defined because the
  property is monotone in t (shrinking F only shrinks traces).
  - (i) Upper bound t*_half <= n^{-omega(1)}: by BKK Thm 1.3 and monotonicity of J^+_S in S, for every C and
    large n, E f > n^{-C} gives an |S| = n/2 with J^+_S > .9.
  - (ii) Lower bound t*_half >= 2^{-(1-H(1/4))n - O(sqrt n)} ~ 2^{-0.189 n}. Take F = Hamming ball of radius
    r = n/4 - C sqrt(n). For every T of size n/2, F|_T is the radius-r ball of {0,1}^T, so J^+_S =
    P(Bin(n/2,1/2) <= r) < 1/2 for every |S| = n/2, while E f = P(Bin(n,1/2) <= r).
  - (iii) Reduction: WLOG F is a down-set, because down-shifts preserve |F| and do not increase any trace:
    D_i(F)|_T ⊆ D_i(F|_T). Then J^+_S(f) = 2^{-n/2} |F ∩ 2^{[n]\S}|.
  - Bollobas-Radcliffe (1995) and Alon-Moshkovitz-Solomon (2018) show that Hamming balls are far from
    trace-optimal for polynomial-size families. Whether one can beat the ball in this exponential regime,
    pushing toward 2^{-o(n)}, is exactly the open content.
  - The BKK random-CNF constructions need m 2^{-k} >~ n to control all 2^n half-sets by a union bound, which
    again gives only exponentially small means at |S| = n/2 (heuristic).
- What remains: the order of log(1/t*_half), currently between omega(log n) and 0.189 n.
- Searches done: as for E3-prop4.
- Most recent source confirming openness: BKK, Theory of Computing 20 (2024), art. 4, Question 2.2 [pdf]:
  "Given 𝜇(𝑓) = 𝑜(1) what can be said about the maximum of the 𝐽+𝑆(𝑓)’s for |𝑆| = 𝑛/2? What is the smallest
  𝑡 such that for each 𝑓 with 𝜇(𝑓) = 𝑡 there is some 𝑆 of size 𝑛/2 with 𝐽+𝑆(𝑓) ≥ 1/2? (Here we assume that
  𝑛 is even.)" A 2014 draft posted on Kalai's blog (file bkk3.pdf) carries the same question as Question 2.7.

### E3-conj  Conjectures appearing in the paper  -- STATUS: SOLVED (all disproved; not targets)
- Chor's 1989 conjecture (coalitions of size an with I^+_S >= 1/2 - c^n): disproved by BKK Thm 1.1.
- Kalai's late-80s conjecture (E f > (1-eps)^n implies a 0.1n coalition with influence 1 - o(1)): disproved by
  BKK Thm 1.2.
- Bollobas-Radcliffe relation (2.4)/(6) (Hamming balls optimal for traces): BKK [TeX]: "was shown in [3] to be
  false for fixed $k$ and (large) $m=n/2$". The corollary with n >> r has a Kalai-Shelah counterexample.
- Searches: as for E3-prop4. Kalai's blog "Nati's influence" update (Feb 2013) [web]: "Both these conjectures
  have now been disproved in a paper with Jeff Kahn: Functions without influential coalitions."

---

## Side leads found during this check (not assigned; checked only lightly)

- Bourgain's points/lines question (oral; recollection by P. Varju, "Remembering Jean Bourgain (1954-2018)",
  Notices AMS 68 (2021), no. 6, p. 957, DOI 10.1090/noti2290). [pdf, math symbols lost in extraction]: "He told
  me there the following problem, which to the best of my knowledge, is still open." The problem: N points in
  the unit square such that the 1/N-neighbourhood of any line contains <= C of them, C absolute. Motivation
  [pdf]: "a possible construction of spherical harmonics as a combination of Gaussian beams, which would have
  ∞ norm bounded by a constant independently of the degree."
  - Later sources: Demeter-Zhang arXiv:2403.10678 (2024) [pdf]: "The following elegant question is deceivingly
    easy-looking, but open." (tube version, Question 1.2) and "This connection has been observed earlier by
    Jean Bourgain, cf. [5] , who popularized Question 1.2 as an attractive toy model." GFR 2026 [pdf]: "While
    Theorem 1 settles Rudin’s problem, it yields no new information on Bourgain’s question."
  - Status: open as of 2024-2026 per these sources; 2025-2026 literature not exhaustively searched.
- Real-sphere analogue of Rudin's problem (GFR 2026): open for every M >= 2. Even a single uniformly flat
  degree-N harmonic on S^{2K} is unknown (Shiffman, Contemp. Math. 644 (2015) 227-240, Cor. 1.4). Not
  Bourgain-stated.
- SOLVED Bourgain-stated question: the Sidon decomposition for (Z/4Z)^I. M. Lewko, arXiv:2606.06669 (June 2026)
  [pdf]: "The special case (Z/4Z)^I was raised as an open problem in Bourgain’s 1985 paper [3] and his 2001
  survey [4]. Our main result answers this question." Here [3] = Bourgain, "Subspaces of L^∞_N, arithmetical
  diameter and Sidon sets", Probability in Banach Spaces V, LNM 1153 (1985) 96-127, and [4] = Bourgain,
  "Λp-sets in analysis: results, problems and related aspects", Handbook of the Geometry of Banach Spaces I
  (2001) 195-232. The Z case stays open [pdf]: "The analogous problem with Γ = Z ... is not addressed by our
  arguments." (ellipsis = omitted words). Catalog workers should mark the (Z/4Z)^I item SOLVED.
- M. Lewko, arXiv:2609.18491 (Sept 2026): negative answers to Kolmogorov's rearrangement problem and Garsia's
  conjecture; [abs]: "A Walsh variant gives $N$-term $\{\pm1\}$-valued systems with $L^2$ maximal norm at least
  $c\log\log N$ in every ordering, matching Bourgain's upper bound." Check whether any Bourgain paper posed the
  sharpness question; if so, it is SOLVED.
- Coalitions on [0,1]^n (BKKKL 1992 setting): the BKKKL coalition corollary was incorrect (Friedgut). Friedgut's
  2004 conjecture was resolved by Chattopadhyay-Gurumukhani arXiv:2609.16401 (O(n/sqrt(log n))). Friedgut
  arXiv:2610.03086 gives a simplified proof with O(n/(eps log n)) for monotone functions. This is Friedgut's
  conjecture, not a Bourgain-stated problem.
